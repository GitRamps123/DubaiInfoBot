import os
import stripe
import logging
from datetime import datetime, timedelta
from typing import Optional, Dict, Any, List, Tuple
from decimal import Decimal

from database import get_db_manager
from activity_tracker import get_activity_tracker
from security_monitor import get_security_monitor
from security_utils import get_input_sanitizer

# Configure logging
logger = logging.getLogger(__name__)

class StripeError(Exception):
    """Custom exception for Stripe-related errors"""
    pass

class PaymentService:
    """
    Comprehensive Stripe payment service for Dubai AI Agent Trip Planning.
    Handles customer management, subscriptions, and payment processing.
    """
    
    def __init__(self):
        """Initialize the payment service with Stripe configuration and security monitoring."""
        # Get Stripe API keys from environment variables
        self.stripe_secret_key = os.getenv("STRIPE_SECRET_KEY")
        self.stripe_publishable_key = os.getenv("STRIPE_PUBLISHABLE_KEY")
        
        if not self.stripe_secret_key:
            logger.warning("STRIPE_SECRET_KEY not found in environment variables")
            raise StripeError("Stripe secret key is required for payment processing")
        
        if not self.stripe_publishable_key:
            logger.warning("STRIPE_PUBLISHABLE_KEY not found in environment variables")
            raise StripeError("Stripe publishable key is required for payment processing")
        
        # Configure Stripe
        stripe.api_key = self.stripe_secret_key
        
        # Trip Planning pricing configuration
        self.trip_planning_price = 999  # $9.99 in cents
        self.currency = "usd"
        self.plan_name = "Trip Planning Premium"
        self.plan_description = "AI-powered Dubai trip planning with personalized itineraries"
        
        # Database manager
        self.db = get_db_manager()
        
        # Security components
        self.activity_tracker = get_activity_tracker()
        self.security_monitor = get_security_monitor()
        self.input_sanitizer = get_input_sanitizer()
        
        logger.info("Payment service initialized successfully with security monitoring")
    
    def get_publishable_key(self) -> str:
        """Get Stripe publishable key for frontend use."""
        return self.stripe_publishable_key
    
    def create_or_get_customer(self, user_id: int, email: str, name: str = None) -> str:
        """
        Create or retrieve a Stripe customer for the user.
        
        Args:
            user_id: Database user ID
            email: Customer email
            name: Customer name (optional)
            
        Returns:
            Stripe customer ID
        """
        try:
            # Check if customer already exists in our database
            existing_customer = self.db.execute_query(
                "SELECT stripe_customer_id FROM subscriptions WHERE user_id = %s AND stripe_customer_id IS NOT NULL LIMIT 1;",
                (user_id,),
                fetch_one=True
            )
            
            if existing_customer and existing_customer['stripe_customer_id']:
                # Verify customer still exists in Stripe
                try:
                    customer = stripe.Customer.retrieve(existing_customer['stripe_customer_id'])
                    if customer and not customer.get('deleted', False):
                        logger.info(f"Retrieved existing Stripe customer: {customer.id}")
                        return customer.id
                except stripe.error.InvalidRequestError:
                    logger.warning(f"Stripe customer {existing_customer['stripe_customer_id']} not found, creating new one")
            
            # Create new Stripe customer
            customer_data = {
                'email': email,
                'metadata': {
                    'user_id': str(user_id),
                    'source': 'dubai_ai_agent'
                }
            }
            
            if name:
                customer_data['name'] = name
            
            customer = stripe.Customer.create(**customer_data)
            
            # Update or create subscription record with customer ID
            self.db.execute_query(
                """
                INSERT INTO subscriptions (user_id, stripe_customer_id, status, plan_type, currency, created_at, updated_at)
                VALUES (%s, %s, 'inactive', 'trip_planning', %s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
                ON CONFLICT (user_id) DO UPDATE SET
                stripe_customer_id = EXCLUDED.stripe_customer_id,
                updated_at = CURRENT_TIMESTAMP;
                """,
                (user_id, customer.id, self.currency),
                fetch_all=False
            )
            
            logger.info(f"Created new Stripe customer: {customer.id}")
            return customer.id
            
        except stripe.error.StripeError as e:
            logger.error(f"Stripe error creating customer: {e}")
            raise StripeError(f"Failed to create customer: {str(e)}")
        except Exception as e:
            logger.error(f"Database error creating customer: {e}")
            raise StripeError(f"Failed to save customer data: {str(e)}")
    
    def create_checkout_session(self, user_id: int, customer_id: str, success_url: str, 
                               cancel_url: str, source_ip: str = None) -> Dict[str, Any]:
        """
        Create a Stripe checkout session for Trip Planning subscription with security monitoring.
        
        Args:
            user_id: Database user ID
            customer_id: Stripe customer ID
            success_url: URL to redirect after successful payment
            cancel_url: URL to redirect after cancelled payment
            source_ip: Source IP address for security monitoring
            
        Returns:
            Dict containing checkout session details
        """
        try:
            # Security check: Detect payment anomalies
            payment_amount = self.trip_planning_price / 100  # Convert to dollars
            self.security_monitor.detect_suspicious_activity(
                user_id=user_id,
                source_ip=source_ip or 'unknown',
                activity_type='payment',
                additional_data={
                    'amount': payment_amount,
                    'currency': self.currency,
                    'plan_type': 'trip_planning'
                }
            )
            
            # Log payment attempt
            self.activity_tracker.log_payment_activity(
                user_id=user_id,
                action_type='payment_attempt',
                result='pending',
                amount=payment_amount,
                currency=self.currency,
                payment_method='stripe_checkout',
                source_ip=source_ip,
                additional_data={
                    'plan_type': 'trip_planning',
                    'customer_id': customer_id
                }
            )
            
            # Create checkout session for subscription
            session = stripe.checkout.Session.create(
                customer=customer_id,
                payment_method_types=['card'],
                line_items=[{
                    'price_data': {
                        'currency': self.currency,
                        'product_data': {
                            'name': self.plan_name,
                            'description': self.plan_description,
                        },
                        'unit_amount': self.trip_planning_price,
                        'recurring': {
                            'interval': 'month',
                            'interval_count': 1,
                        },
                    },
                    'quantity': 1,
                }],
                mode='subscription',
                success_url=success_url,
                cancel_url=cancel_url,
                metadata={
                    'user_id': str(user_id),
                    'plan_type': 'trip_planning',
                    'source_ip': source_ip or 'unknown'
                },
                subscription_data={
                    'metadata': {
                        'user_id': str(user_id),
                        'plan_type': 'trip_planning'
                    }
                }
            )
            
            logger.info(f"Created checkout session: {session.id} for user: {user_id} from {source_ip}")
            
            return {
                'session_id': session.id,
                'session_url': session.url,
                'customer_id': customer_id
            }
            
        except stripe.error.StripeError as e:
            # Log payment failure
            self.activity_tracker.log_payment_activity(
                user_id=user_id,
                action_type='payment_failure',
                result='failure',
                amount=payment_amount,
                currency=self.currency,
                source_ip=source_ip,
                additional_data={'error': str(e)}
            )
            logger.error(f"Stripe error creating checkout session: {e}")
            raise StripeError(f"Failed to create checkout session: {str(e)}")
    
    def handle_successful_payment(self, session_id: str) -> bool:
        """
        Handle successful payment by updating subscription status with security logging.
        
        Args:
            session_id: Stripe checkout session ID
            
        Returns:
            True if handled successfully, False otherwise
        """
        try:
            # Retrieve the session
            session = stripe.checkout.Session.retrieve(session_id)
            
            if session.payment_status != 'paid':
                logger.warning(f"Session {session_id} payment not completed")
                return False
            
            # Get subscription details
            subscription = stripe.Subscription.retrieve(session.subscription)
            user_id = int(session.metadata.get('user_id'))
            source_ip = session.metadata.get('source_ip', 'unknown')
            
            # Calculate subscription period
            current_period_start = datetime.fromtimestamp(subscription.current_period_start)
            current_period_end = datetime.fromtimestamp(subscription.current_period_end)
            payment_amount = self.trip_planning_price / 100  # Convert to dollars
            
            # Update subscription in database
            result = self.db.execute_update(
                """
                UPDATE subscriptions 
                SET stripe_subscription_id = %s,
                    status = %s,
                    amount_cents = %s,
                    current_period_start = %s,
                    current_period_end = %s,
                    updated_at = CURRENT_TIMESTAMP
                WHERE user_id = %s;
                """,
                (
                    subscription.id,
                    'active',
                    self.trip_planning_price,
                    current_period_start,
                    current_period_end,
                    user_id
                )
            )
            
            if result > 0:
                # Log successful payment
                self.activity_tracker.log_payment_activity(
                    user_id=user_id,
                    action_type='payment_success',
                    result='success',
                    amount=payment_amount,
                    currency=self.currency,
                    payment_method='stripe_checkout',
                    transaction_id=session_id,
                    source_ip=source_ip,
                    additional_data={
                        'subscription_id': subscription.id,
                        'plan_type': 'trip_planning',
                        'period_start': current_period_start.isoformat(),
                        'period_end': current_period_end.isoformat()
                    }
                )
                
                # Log subscription activity
                self.activity_tracker.log_subscription_activity(
                    user_id=user_id,
                    action_type='subscription_create',
                    result='success',
                    subscription_id=subscription.id,
                    plan_type='trip_planning',
                    amount=payment_amount,
                    source_ip=source_ip,
                    additional_data={
                        'stripe_session_id': session_id,
                        'payment_status': session.payment_status
                    }
                )
                
                logger.info(f"Successfully activated subscription for user: {user_id} from {source_ip}")
                return True
            else:
                # Log failure
                self.activity_tracker.log_payment_activity(
                    user_id=user_id,
                    action_type='payment_failure',
                    result='failure',
                    amount=payment_amount,
                    currency=self.currency,
                    source_ip=source_ip,
                    additional_data={'error': 'Database update failed'}
                )
                logger.error(f"Failed to update subscription for user: {user_id}")
                return False
                
        except stripe.error.StripeError as e:
            logger.error(f"Stripe error handling successful payment: {e}")
            return False
        except Exception as e:
            logger.error(f"Database error handling successful payment: {e}")
            return False
    
    def get_user_subscription(self, user_id: int) -> Optional[Dict[str, Any]]:
        """
        Get user's subscription details.
        
        Args:
            user_id: Database user ID
            
        Returns:
            Subscription details or None if not found
        """
        try:
            subscription = self.db.execute_query(
                """
                SELECT * FROM subscriptions 
                WHERE user_id = %s 
                ORDER BY created_at DESC 
                LIMIT 1;
                """,
                (user_id,),
                fetch_one=True
            )
            
            if subscription:
                return dict(subscription)
            return None
            
        except Exception as e:
            logger.error(f"Error retrieving subscription for user {user_id}: {e}")
            return None
    
    def is_subscription_active(self, user_id: int) -> bool:
        """
        Check if user has an active subscription.
        
        Args:
            user_id: Database user ID
            
        Returns:
            True if subscription is active, False otherwise
        """
        try:
            subscription = self.get_user_subscription(user_id)
            
            if not subscription:
                return False
            
            # Check database status
            if subscription['status'] != 'active':
                return False
            
            # Check if subscription period is still valid
            if subscription['current_period_end']:
                current_time = datetime.now()
                if current_time > subscription['current_period_end']:
                    # Subscription expired, update status
                    self.db.execute_update(
                        "UPDATE subscriptions SET status = 'expired', updated_at = CURRENT_TIMESTAMP WHERE user_id = %s;",
                        (user_id,)
                    )
                    return False
            
            # Double-check with Stripe if we have a subscription ID
            if subscription.get('stripe_subscription_id'):
                try:
                    stripe_subscription = stripe.Subscription.retrieve(subscription['stripe_subscription_id'])
                    if stripe_subscription.status not in ['active', 'trialing']:
                        # Update local status to match Stripe
                        self.db.execute_update(
                            "UPDATE subscriptions SET status = %s, updated_at = CURRENT_TIMESTAMP WHERE user_id = %s;",
                            (stripe_subscription.status, user_id)
                        )
                        return False
                except stripe.error.StripeError as e:
                    logger.warning(f"Could not verify Stripe subscription: {e}")
            
            return True
            
        except Exception as e:
            logger.error(f"Error checking subscription status for user {user_id}: {e}")
            return False
    
    def cancel_subscription(self, user_id: int) -> Tuple[bool, str]:
        """
        Cancel user's subscription.
        
        Args:
            user_id: Database user ID
            
        Returns:
            Tuple of (success, message)
        """
        try:
            subscription = self.get_user_subscription(user_id)
            
            if not subscription:
                return False, "No subscription found"
            
            if subscription['status'] != 'active':
                return False, "Subscription is not active"
            
            stripe_subscription_id = subscription.get('stripe_subscription_id')
            if stripe_subscription_id:
                # Cancel in Stripe
                stripe.Subscription.modify(
                    stripe_subscription_id,
                    cancel_at_period_end=True
                )
                
                # Update local status
                self.db.execute_update(
                    "UPDATE subscriptions SET status = 'cancelled', updated_at = CURRENT_TIMESTAMP WHERE user_id = %s;",
                    (user_id,)
                )
                
                logger.info(f"Cancelled subscription for user: {user_id}")
                return True, "Subscription cancelled successfully"
            else:
                return False, "No Stripe subscription ID found"
                
        except stripe.error.StripeError as e:
            logger.error(f"Stripe error cancelling subscription: {e}")
            return False, f"Failed to cancel subscription: {str(e)}"
        except Exception as e:
            logger.error(f"Database error cancelling subscription: {e}")
            return False, "Failed to update subscription status"
    
    def get_payment_history(self, user_id: int, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Get user's payment history from Stripe.
        
        Args:
            user_id: Database user ID
            limit: Maximum number of payments to retrieve
            
        Returns:
            List of payment records
        """
        try:
            subscription = self.get_user_subscription(user_id)
            
            if not subscription or not subscription.get('stripe_customer_id'):
                return []
            
            # Get payment intents for the customer
            payments = stripe.PaymentIntent.list(
                customer=subscription['stripe_customer_id'],
                limit=limit
            )
            
            payment_history = []
            for payment in payments.data:
                payment_history.append({
                    'id': payment.id,
                    'amount': payment.amount / 100,  # Convert cents to dollars
                    'currency': payment.currency.upper(),
                    'status': payment.status,
                    'created': datetime.fromtimestamp(payment.created),
                    'description': payment.description or 'Trip Planning Subscription'
                })
            
            return payment_history
            
        except stripe.error.StripeError as e:
            logger.error(f"Stripe error retrieving payment history: {e}")
            return []
        except Exception as e:
            logger.error(f"Error retrieving payment history: {e}")
            return []
    
    def create_billing_portal_session(self, customer_id: str, return_url: str) -> Optional[str]:
        """
        Create a Stripe billing portal session for subscription management.
        
        Args:
            customer_id: Stripe customer ID
            return_url: URL to return to after portal session
            
        Returns:
            Billing portal URL or None if failed
        """
        try:
            session = stripe.billing_portal.Session.create(
                customer=customer_id,
                return_url=return_url
            )
            
            return session.url
            
        except stripe.error.StripeError as e:
            logger.error(f"Stripe error creating billing portal session: {e}")
            return None
    
    def handle_webhook(self, payload: str, sig_header: str) -> bool:
        """
        Handle Stripe webhook events.
        
        Args:
            payload: Webhook payload
            sig_header: Stripe signature header
            
        Returns:
            True if handled successfully, False otherwise
        """
        # Note: In production, you should set up a webhook endpoint secret
        webhook_secret = os.getenv("STRIPE_WEBHOOK_SECRET")
        
        if not webhook_secret:
            logger.warning("No webhook secret configured, skipping signature verification")
            return False
        
        try:
            event = stripe.Webhook.construct_event(payload, sig_header, webhook_secret)
        except ValueError:
            logger.error("Invalid payload")
            return False
        except stripe.error.SignatureVerificationError:
            logger.error("Invalid signature")
            return False
        
        # Handle the event
        if event['type'] == 'invoice.payment_succeeded':
            self._handle_payment_succeeded(event['data']['object'])
        elif event['type'] == 'invoice.payment_failed':
            self._handle_payment_failed(event['data']['object'])
        elif event['type'] == 'customer.subscription.deleted':
            self._handle_subscription_deleted(event['data']['object'])
        else:
            logger.info(f"Unhandled event type: {event['type']}")
        
        return True
    
    def _handle_payment_succeeded(self, invoice):
        """Handle successful payment webhook."""
        subscription_id = invoice.get('subscription')
        if subscription_id:
            # Update subscription status in database
            self.db.execute_update(
                "UPDATE subscriptions SET status = 'active', updated_at = CURRENT_TIMESTAMP WHERE stripe_subscription_id = %s;",
                (subscription_id,)
            )
            logger.info(f"Payment succeeded for subscription: {subscription_id}")
    
    def _handle_payment_failed(self, invoice):
        """Handle failed payment webhook."""
        subscription_id = invoice.get('subscription')
        if subscription_id:
            # Update subscription status in database
            self.db.execute_update(
                "UPDATE subscriptions SET status = 'payment_failed', updated_at = CURRENT_TIMESTAMP WHERE stripe_subscription_id = %s;",
                (subscription_id,)
            )
            logger.info(f"Payment failed for subscription: {subscription_id}")
    
    def _handle_subscription_deleted(self, subscription):
        """Handle subscription deletion webhook."""
        subscription_id = subscription.get('id')
        if subscription_id:
            # Update subscription status in database
            self.db.execute_update(
                "UPDATE subscriptions SET status = 'cancelled', updated_at = CURRENT_TIMESTAMP WHERE stripe_subscription_id = %s;",
                (subscription_id,)
            )
            logger.info(f"Subscription deleted: {subscription_id}")

# Global payment service instance
_payment_service = None

def get_payment_service() -> PaymentService:
    """
    Get global payment service instance (singleton pattern).
    
    Returns:
        PaymentService instance
    """
    global _payment_service
    if _payment_service is None:
        try:
            _payment_service = PaymentService()
        except StripeError as e:
            logger.error(f"Failed to initialize payment service: {e}")
            raise
    return _payment_service

def is_payment_service_available() -> bool:
    """
    Check if payment service is available (Stripe keys configured).
    
    Returns:
        True if payment service can be initialized, False otherwise
    """
    try:
        get_payment_service()
        return True
    except StripeError:
        return False
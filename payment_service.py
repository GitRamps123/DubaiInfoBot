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
        
        # Trip Planning pricing configuration (30-day access pass)
        self.trip_planning_price = 999  # $9.99 in cents
        self.currency = "usd"
        self.plan_name = "30-Day Access Pass"
        self.plan_description = "Unlimited Dubai trip planning for 30 days - No subscription, no auto-renewal"
        self.pass_duration_days = 30  # Access pass valid for 30 days
        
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
        Create a Stripe checkout session for 30-day access pass (one-time payment).
        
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
                    'plan_type': '30_day_access_pass'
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
                    'plan_type': '30_day_access_pass',
                    'customer_id': customer_id
                }
            )
            
            # Create checkout session for ONE-TIME payment (not subscription)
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
                        # NO recurring - this is one-time payment
                    },
                    'quantity': 1,
                }],
                mode='payment',  # Changed from 'subscription' to 'payment'
                success_url=success_url,
                cancel_url=cancel_url,
                metadata={
                    'user_id': str(user_id),
                    'plan_type': '30_day_access_pass',
                    'source_ip': source_ip or 'unknown',
                    'duration_days': str(self.pass_duration_days)
                }
            )
            
            logger.info(f"Created 30-day pass checkout session: {session.id} for user: {user_id} from {source_ip}")
            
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
        Handle successful payment by creating a 30-day access pass.
        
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
            
            # Get payment details
            user_id = int(session.metadata.get('user_id'))
            source_ip = session.metadata.get('source_ip', 'unknown')
            payment_intent_id = session.payment_intent
            payment_amount = self.trip_planning_price / 100  # Convert to dollars
            
            # Calculate access pass period (30 days from now)
            purchase_date = datetime.now()
            expiry_date = purchase_date + timedelta(days=self.pass_duration_days)
            
            # Get current pass number for this user
            existing_passes = self.db.execute_query(
                "SELECT MAX(pass_number) as max_pass FROM access_passes WHERE user_id = %s;",
                (user_id,),
                fetch_one=True
            )
            pass_number = (existing_passes['max_pass'] or 0) + 1 if existing_passes else 1
            
            # Create access pass in database
            pass_id = self.db.execute_insert(
                """
                INSERT INTO access_passes (
                    user_id, purchase_date, expiry_date, amount_paid, 
                    stripe_payment_id, is_active, pass_number, created_at, updated_at
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
                RETURNING id;
                """,
                (
                    user_id,
                    purchase_date,
                    expiry_date,
                    self.trip_planning_price,
                    payment_intent_id,
                    True,
                    pass_number
                ),
                return_id=True
            )
            
            if pass_id:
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
                        'access_pass_id': pass_id,
                        'plan_type': '30_day_access_pass',
                        'purchase_date': purchase_date.isoformat(),
                        'expiry_date': expiry_date.isoformat(),
                        'pass_number': pass_number,
                        'payment_intent_id': payment_intent_id
                    }
                )
                
                logger.info(f"Successfully created 30-day access pass #{pass_number} for user: {user_id} from {source_ip} (expires: {expiry_date})")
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
                    additional_data={'error': 'Database insert failed'}
                )
                logger.error(f"Failed to create access pass for user: {user_id}")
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
    
    # ==================== ACCESS PASS METHODS (30-DAY SYSTEM) ====================
    
    def get_user_access_passes(self, user_id: int) -> List[Dict[str, Any]]:
        """
        Get all access passes for a user (active and expired).
        
        Args:
            user_id: Database user ID
            
        Returns:
            List of access pass records
        """
        try:
            passes = self.db.execute_query(
                """
                SELECT * FROM access_passes 
                WHERE user_id = %s 
                ORDER BY purchase_date DESC;
                """,
                (user_id,),
                fetch_all=True
            )
            
            if passes:
                return [dict(p) for p in passes]
            return []
            
        except Exception as e:
            logger.error(f"Error retrieving access passes for user {user_id}: {e}")
            return []
    
    def is_access_pass_active(self, user_id: int) -> bool:
        """
        Check if user has an active 30-day access pass.
        
        Args:
            user_id: Database user ID
            
        Returns:
            True if user has active access pass, False otherwise
        """
        try:
            # Deactivate expired passes first
            self.deactivate_expired_passes(user_id)
            
            # Check for active pass
            active_pass = self.db.execute_query(
                """
                SELECT * FROM access_passes 
                WHERE user_id = %s 
                AND is_active = TRUE 
                AND expiry_date > CURRENT_TIMESTAMP 
                ORDER BY expiry_date DESC 
                LIMIT 1;
                """,
                (user_id,),
                fetch_one=True
            )
            
            return active_pass is not None
            
        except Exception as e:
            logger.error(f"Error checking access pass status for user {user_id}: {e}")
            return False
    
    def get_active_access_pass(self, user_id: int) -> Optional[Dict[str, Any]]:
        """
        Get user's active access pass with days remaining calculation.
        
        Args:
            user_id: Database user ID
            
        Returns:
            Access pass details with days_remaining or None
        """
        try:
            # Deactivate expired passes first
            self.deactivate_expired_passes(user_id)
            
            # Get active pass
            active_pass = self.db.execute_query(
                """
                SELECT * FROM access_passes 
                WHERE user_id = %s 
                AND is_active = TRUE 
                AND expiry_date > CURRENT_TIMESTAMP 
                ORDER BY expiry_date DESC 
                LIMIT 1;
                """,
                (user_id,),
                fetch_one=True
            )
            
            if active_pass:
                pass_dict = dict(active_pass)
                # Calculate days remaining
                now = datetime.now()
                days_remaining = (active_pass['expiry_date'] - now).days
                hours_remaining = (active_pass['expiry_date'] - now).seconds // 3600
                pass_dict['days_remaining'] = days_remaining
                pass_dict['hours_remaining'] = hours_remaining
                pass_dict['is_expiring_soon'] = days_remaining <= 3  # Expiring within 3 days
                return pass_dict
            
            return None
            
        except Exception as e:
            logger.error(f"Error retrieving active access pass for user {user_id}: {e}")
            return None
    
    def deactivate_expired_passes(self, user_id: int = None):
        """
        Mark expired access passes as inactive.
        
        Args:
            user_id: Database user ID (optional, if None updates all users)
        """
        try:
            if user_id:
                # Deactivate for specific user
                result = self.db.execute_update(
                    """
                    UPDATE access_passes 
                    SET is_active = FALSE, updated_at = CURRENT_TIMESTAMP 
                    WHERE user_id = %s 
                    AND is_active = TRUE 
                    AND expiry_date <= CURRENT_TIMESTAMP;
                    """,
                    (user_id,)
                )
            else:
                # Deactivate for all users (maintenance task)
                result = self.db.execute_update(
                    """
                    UPDATE access_passes 
                    SET is_active = FALSE, updated_at = CURRENT_TIMESTAMP 
                    WHERE is_active = TRUE 
                    AND expiry_date <= CURRENT_TIMESTAMP;
                    """
                )
            
            if result > 0:
                logger.info(f"Deactivated {result} expired access pass(es)")
                
        except Exception as e:
            logger.error(f"Error deactivating expired passes: {e}")
    
    # ==================== END ACCESS PASS METHODS ====================
    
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
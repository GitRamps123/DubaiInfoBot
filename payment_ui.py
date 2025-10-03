import streamlit as st
import streamlit.components.v1 as components
import logging
from datetime import datetime
from typing import Optional, Dict, Any
import json

from payment_service import get_payment_service, is_payment_service_available, StripeError
from auth_ui import get_current_user

# Configure logging
logger = logging.getLogger(__name__)

class PaymentUI:
    """
    Streamlit payment UI components for Dubai AI Agent Trip Planning.
    Provides pricing pages, subscription management, and payment flows.
    """
    
    def __init__(self):
        """Initialize payment UI."""
        try:
            self.payment_service = get_payment_service()
            self.service_available = True
        except StripeError as e:
            logger.warning(f"Payment service not available: {e}")
            self.service_available = False
            self.payment_service = None
    
    def show_pricing_page(self):
        """Display the Trip Planning Premium pricing page."""
        st.header("🌟 Unlock Dubai Trip Planning Premium")
        
        # Hero section
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("""
            ### Transform your Dubai experience with AI-powered trip planning!
            
            Get personalized, day-by-day itineraries tailored to your preferences, budget, and travel style.
            """)
            
            # Feature highlights
            st.markdown("""
            **✨ What you'll get with Trip Planning Premium:**
            
            🗓️ **Personalized Itineraries**
            - Custom day-by-day plans based on your preferences
            - Smart recommendations for attractions, dining, and activities
            - Optimized routes to save time and money
            
            🏨 **Smart Accommodation Suggestions**
            - Hotels matched to your budget and location preferences
            - Family-friendly options and accessibility considerations
            - Real-time availability and pricing
            
            🚗 **Transportation Planning**
            - Best routes using metro, taxi, or walking
            - Time estimates and cost calculations
            - Traffic-aware scheduling
            
            💰 **Budget Optimization**
            - Detailed cost breakdowns per day
            - Money-saving tips and alternatives
            - Free attraction recommendations
            
            📱 **Interactive Planning Tools**
            - Modify and customize your itinerary
            - Save multiple trip versions
            - Export to calendar and maps
            
            🎯 **Specialized Experiences**
            - Family trips with kid-friendly activities
            - Cultural and heritage tours
            - Adventure and outdoor experiences
            - Shopping and dining focused trips
            """)
        
        with col2:
            # Pricing card
            st.markdown("""
            <div style="border: 2px solid #1f77b4; border-radius: 10px; padding: 20px; background-color: #f0f8ff; margin: 20px 0;">
                <h3 style="text-align: center; color: #1f77b4; margin-top: 0;">Trip Planning Premium</h3>
                <div style="text-align: center;">
                    <div style="font-size: 48px; font-weight: bold; color: #1f77b4;">$9.99</div>
                    <div style="font-size: 16px; color: #666; margin-bottom: 20px;">per month</div>
                    <div style="background-color: #e8f4fd; padding: 10px; border-radius: 5px; margin-bottom: 20px;">
                        <strong>🎉 Limited Time Offer</strong><br>
                        First month only $4.99!
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Check authentication and subscription status
            current_user = get_current_user()
            if current_user:
                if self.service_available:
                    subscription = self.payment_service.get_user_subscription(current_user['user_id'])
                    is_active = self.payment_service.is_subscription_active(current_user['user_id'])
                    
                    if is_active:
                        st.success("✅ You have an active subscription!")
                        if st.button("Manage Subscription", type="secondary"):
                            self.show_subscription_management()
                    else:
                        if st.button("🚀 Start Premium Trip Planning", type="primary", use_container_width=True):
                            self.initiate_checkout(current_user)
                else:
                    st.error("Payment system is currently unavailable. Please try again later.")
            else:
                st.info("👆 Please log in to subscribe to Trip Planning Premium")
                if st.button("Log In", type="secondary", use_container_width=True):
                    st.session_state.auth_mode = 'login'
                    st.rerun()
        
        # Testimonials/Social proof section
        st.markdown("---")
        st.subheader("🌟 What our users say:")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            > *"The AI trip planner created a perfect 5-day itinerary for my family. We saw everything we wanted without the stress!"*
            
            **Sarah M.** - Family traveler
            """)
        
        with col2:
            st.markdown("""
            > *"Saved me hours of planning and discovered hidden gems I never would have found on my own."*
            
            **Ahmed K.** - Solo traveler
            """)
        
        with col3:
            st.markdown("""
            > *"The budget breakdown was spot-on and helped us make the most of our honeymoon budget."*
            
            **Emma & David** - Couples trip
            """)
        
        # FAQ section
        st.markdown("---")
        st.subheader("❓ Frequently Asked Questions")
        
        with st.expander("Can I cancel my subscription anytime?"):
            st.write("Yes! You can cancel your subscription at any time. You'll continue to have access until the end of your current billing period.")
        
        with st.expander("What if I'm not satisfied with the trip planning?"):
            st.write("We offer a 7-day money-back guarantee. If you're not completely satisfied, contact us for a full refund.")
        
        with st.expander("How is this different from free trip advice?"):
            st.write("Premium trip planning provides detailed, personalized itineraries with specific recommendations, timing, and budget breakdowns. The free version offers general advice and suggestions.")
        
        with st.expander("Can I use this for multiple trips?"):
            st.write("Absolutely! Your subscription gives you unlimited access to create as many trip plans as you want for Dubai and the UAE.")
        
        with st.expander("Is my payment information secure?"):
            st.write("Yes! We use Stripe for payment processing, which meets the highest security standards. We never store your credit card information.")
    
    def initiate_checkout(self, user_data: Dict[str, Any]):
        """Initiate Stripe checkout process."""
        if not self.service_available:
            st.error("Payment system is currently unavailable.")
            return
        
        try:
            with st.spinner("Setting up your checkout..."):
                # Create or get Stripe customer
                customer_name = f"{user_data.get('first_name', '')} {user_data.get('last_name', '')}".strip()
                if not customer_name:
                    customer_name = None
                
                customer_id = self.payment_service.create_or_get_customer(
                    user_id=user_data['user_id'],
                    email=user_data['email'],
                    name=customer_name
                )
                
                # Create checkout session
                success_url = "http://0.0.0.0:5000/?payment_success=1"
                cancel_url = "http://0.0.0.0:5000/?payment_cancelled=1"
                
                checkout_session = self.payment_service.create_checkout_session(
                    user_id=user_data['user_id'],
                    customer_id=customer_id,
                    success_url=success_url,
                    cancel_url=cancel_url
                )
                
                # Redirect to Stripe checkout
                st.markdown(f"[Continue to Checkout]({checkout_session['session_url']})", unsafe_allow_html=True)
                
                # Also provide a JavaScript redirect for better UX
                components.html(f"""
                <script>
                    window.location.href = "{checkout_session['session_url']}";
                </script>
                <div style="text-align: center; padding: 20px;">
                    <p>Redirecting to secure checkout...</p>
                    <p><a href="{checkout_session['session_url']}" style="color: #1f77b4; text-decoration: none; font-weight: bold;">Click here if you're not redirected automatically</a></p>
                </div>
                """, height=100)
                
        except StripeError as e:
            st.error(f"Failed to create checkout session: {e}")
            logger.error(f"Checkout error for user {user_data['user_id']}: {e}")
        except Exception as e:
            st.error("An unexpected error occurred. Please try again.")
            logger.error(f"Unexpected checkout error: {e}")
    
    def show_subscription_management(self):
        """Display subscription management interface."""
        st.header("🎛️ Manage Your Subscription")
        
        current_user = get_current_user()
        if not current_user:
            st.error("Please log in to manage your subscription.")
            return
        
        if not self.service_available:
            st.error("Payment management is currently unavailable.")
            return
        
        try:
            # Get subscription details
            subscription = self.payment_service.get_user_subscription(current_user['user_id'])
            is_active = self.payment_service.is_subscription_active(current_user['user_id'])
            
            if not subscription:
                st.info("You don't have a subscription yet.")
                if st.button("Subscribe to Trip Planning Premium"):
                    self.show_pricing_page()
                return
            
            # Display subscription status
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.subheader("Current Subscription")
                
                status_color = {
                    'active': 'green',
                    'cancelled': 'orange',
                    'expired': 'red',
                    'payment_failed': 'red',
                    'inactive': 'gray'
                }.get(subscription['status'], 'gray')
                
                st.markdown(f"""
                **Plan:** Trip Planning Premium  
                **Status:** <span style="color: {status_color};">●</span> {subscription['status'].title()}  
                **Price:** ${subscription.get('amount_cents', 999) / 100:.2f}/month  
                """, unsafe_allow_html=True)
                
                if subscription.get('current_period_end'):
                    if is_active:
                        st.success(f"✅ Active until: {subscription['current_period_end'].strftime('%B %d, %Y')}")
                    else:
                        st.warning(f"⚠️ Expired on: {subscription['current_period_end'].strftime('%B %d, %Y')}")
                
                # Show what's included
                st.markdown("""
                **Included in your plan:**
                - ✅ Unlimited personalized trip itineraries
                - ✅ Smart budget optimization
                - ✅ Transportation planning
                - ✅ Accommodation suggestions
                - ✅ Interactive planning tools
                """)
            
            with col2:
                st.subheader("Quick Actions")
                
                if is_active:
                    # Billing portal button
                    if subscription.get('stripe_customer_id'):
                        if st.button("💳 Billing & Payment Methods", use_container_width=True):
                            billing_url = self.payment_service.create_billing_portal_session(
                                customer_id=subscription['stripe_customer_id'],
                                return_url="http://0.0.0.0:5000/"
                            )
                            if billing_url:
                                components.html(f"""
                                <script>
                                    window.open("{billing_url}", "_blank");
                                </script>
                                <p><a href="{billing_url}" target="_blank">Open Billing Portal</a></p>
                                """, height=50)
                    
                    # Cancel subscription
                    if subscription['status'] == 'active':
                        if st.button("❌ Cancel Subscription", use_container_width=True, type="secondary"):
                            if st.checkbox("I understand I'll lose access to premium features"):
                                success, message = self.payment_service.cancel_subscription(current_user['user_id'])
                                if success:
                                    st.success(message)
                                    st.rerun()
                                else:
                                    st.error(message)
                else:
                    # Reactivate subscription
                    if st.button("🚀 Reactivate Premium", use_container_width=True, type="primary"):
                        self.initiate_checkout(current_user)
            
            # Payment history
            st.markdown("---")
            st.subheader("💳 Payment History")
            
            payment_history = self.payment_service.get_payment_history(current_user['user_id'])
            
            if payment_history:
                for payment in payment_history:
                    status_emoji = {
                        'succeeded': '✅',
                        'failed': '❌',
                        'pending': '⏳',
                        'cancelled': '🚫'
                    }.get(payment['status'], '❓')
                    
                    col1, col2, col3, col4 = st.columns([1, 2, 1, 1])
                    with col1:
                        st.text(status_emoji)
                    with col2:
                        st.text(payment['description'])
                    with col3:
                        st.text(f"${payment['amount']:.2f}")
                    with col4:
                        st.text(payment['created'].strftime('%m/%d/%y'))
            else:
                st.info("No payment history available.")
                
        except Exception as e:
            st.error("Failed to load subscription details.")
            logger.error(f"Subscription management error: {e}")
    
    def show_upgrade_prompt(self, feature_name: str = "Trip Planning"):
        """Show upgrade prompt for premium features."""
        st.warning(f"🔒 **{feature_name}** is a premium feature")
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f"""
            Unlock personalized trip planning with AI-powered recommendations tailored just for you.
            
            **Premium includes:**
            - Detailed day-by-day itineraries
            - Budget optimization
            - Transportation planning
            - Interactive customization tools
            """)
        
        with col2:
            if st.button("🌟 Upgrade Now", type="primary", use_container_width=True):
                st.session_state.show_pricing = True
                st.rerun()
    
    def handle_payment_success(self):
        """Handle successful payment return."""
        st.success("🎉 **Payment Successful!**")
        st.balloons()
        
        st.markdown("""
        Welcome to **Trip Planning Premium**! 
        
        You now have access to:
        - ✅ Personalized AI trip planning
        - ✅ Detailed itineraries
        - ✅ Budget optimization tools
        - ✅ Interactive planning features
        
        Ready to plan your perfect Dubai trip?
        """)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗓️ Start Planning My Trip", type="primary"):
                st.session_state.active_tab = 'trip_planning'
                st.rerun()
        
        with col2:
            if st.button("🎛️ Manage Subscription"):
                self.show_subscription_management()
    
    def handle_payment_cancelled(self):
        """Handle cancelled payment return."""
        st.info("💭 **Payment Cancelled**")
        
        st.markdown("""
        No worries! Your payment was cancelled and you weren't charged.
        
        You can still:
        - ✅ Get general Dubai advice and recommendations
        - ✅ Ask questions about attractions, dining, and activities
        - ✅ Receive location-based suggestions
        
        Ready to upgrade when you want personalized trip planning?
        """)
        
        if st.button("🌟 View Premium Features", type="primary"):
            self.show_pricing_page()
    
    def get_subscription_status_badge(self, user_id: int) -> str:
        """Get HTML badge for subscription status."""
        if not self.service_available:
            return ""
        
        is_active = self.payment_service.is_subscription_active(user_id)
        
        if is_active:
            return '<span style="background-color: #d4edda; color: #155724; padding: 2px 8px; border-radius: 12px; font-size: 12px; font-weight: bold;">✨ PREMIUM</span>'
        else:
            return '<span style="background-color: #f8d7da; color: #721c24; padding: 2px 8px; border-radius: 12px; font-size: 12px; font-weight: bold;">FREE</span>'

# Global payment UI instance
_payment_ui = None

def get_payment_ui() -> PaymentUI:
    """
    Get global payment UI instance (singleton pattern).
    
    Returns:
        PaymentUI instance
    """
    global _payment_ui
    if _payment_ui is None:
        _payment_ui = PaymentUI()
    return _payment_ui

def show_pricing_page():
    """Show pricing page using global UI instance."""
    ui = get_payment_ui()
    ui.show_pricing_page()

def show_subscription_management():
    """Show subscription management using global UI instance."""
    ui = get_payment_ui()
    ui.show_subscription_management()

def show_upgrade_prompt(feature_name: str = "Trip Planning"):
    """Show upgrade prompt using global UI instance."""
    ui = get_payment_ui()
    ui.show_upgrade_prompt(feature_name)

def handle_payment_callbacks():
    """Handle payment success/failure callbacks."""
    ui = get_payment_ui()
    
    # Check URL parameters for payment status
    query_params = st.query_params
    
    if 'payment_success' in query_params:
        ui.handle_payment_success()
        # Clear the URL parameter
        st.query_params.clear()
        return True
    elif 'payment_cancelled' in query_params:
        ui.handle_payment_cancelled()
        # Clear the URL parameter
        st.query_params.clear()
        return True
    
    return False

def is_user_premium(user_id: int) -> bool:
    """Check if user has active 30-day access pass."""
    if not is_payment_service_available():
        return False
    
    try:
        payment_service = get_payment_service()
        return payment_service.is_access_pass_active(user_id)
    except Exception as e:
        logger.error(f"Error checking premium status: {e}")
        return False

def get_subscription_badge(user_id: int) -> str:
    """Get subscription status badge HTML."""
    ui = get_payment_ui()
    return ui.get_subscription_status_badge(user_id)
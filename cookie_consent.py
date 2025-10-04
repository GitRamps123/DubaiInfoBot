"""
Cookie Consent Management System for Dubai AI Agent
Handles cookie consent banner, preference tracking, and GDPR compliance.
"""

import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime, timedelta
from typing import Dict, Any, Optional
import json
import logging
from database import get_db_manager

# Configure logging
logger = logging.getLogger(__name__)


class CookieConsentManager:
    """
    Comprehensive cookie consent management for GDPR and CCPA compliance.
    Handles consent banner, preference tracking, and user consent management.
    """
    
    def __init__(self):
        self.db_manager = get_db_manager()
        
        # Cookie categories
        self.cookie_categories = {
            'essential': {
                'name': 'Essential Cookies',
                'description': 'Required for website functionality and security',
                'required': True,
                'enabled': True
            },
            'analytics': {
                'name': 'Analytics & Performance',
                'description': 'Help us understand how visitors use our website',
                'required': False,
                'enabled': False
            },
            'functional': {
                'name': 'Functionality',
                'description': 'Remember your preferences and personalize your experience',
                'required': False,
                'enabled': False
            },
            'marketing': {
                'name': 'Marketing & Advertising',
                'description': 'Deliver relevant advertisements and track marketing effectiveness',
                'required': False,
                'enabled': False
            }
        }
        
        # Initialize session state
        self._init_session_state()
    
    def _init_session_state(self):
        """Initialize cookie consent session state variables."""
        if 'cookie_consent_shown' not in st.session_state:
            st.session_state.cookie_consent_shown = False
        
        if 'cookie_preferences' not in st.session_state:
            st.session_state.cookie_preferences = {}
        
        if 'consent_timestamp' not in st.session_state:
            st.session_state.consent_timestamp = None
        
        if 'consent_version' not in st.session_state:
            st.session_state.consent_version = "1.0"  # Track consent policy version
    
    def get_user_consent_status(self, user_id: Optional[int] = None) -> Dict[str, Any]:
        """
        Get user's current consent status from database or session.
        
        Args:
            user_id: User ID for authenticated users
            
        Returns:
            Dictionary with consent preferences and metadata
        """
        try:
            # For authenticated users, check database
            if user_id:
                with self.db_manager.get_connection() as conn:
                    cursor = conn.cursor()
                    cursor.execute("""
                        SELECT consent_data, consent_timestamp, consent_version
                        FROM user_consent 
                        WHERE user_id = %s 
                        ORDER BY consent_timestamp DESC 
                        LIMIT 1
                    """, (user_id,))
                    
                    result = cursor.fetchone()
                    if result:
                        return {
                            'preferences': json.loads(result[0]),
                            'timestamp': result[1],
                            'version': result[2],
                            'source': 'database'
                        }
            
            # Fall back to session state
            return {
                'preferences': st.session_state.cookie_preferences,
                'timestamp': st.session_state.consent_timestamp,
                'version': st.session_state.consent_version,
                'source': 'session'
            }
            
        except Exception as e:
            logger.error(f"Error getting consent status: {e}")
            return {
                'preferences': {},
                'timestamp': None,
                'version': None,
                'source': 'error'
            }
    
    def save_consent_preferences(self, preferences: Dict[str, bool], user_id: Optional[int] = None):
        """
        Save user consent preferences to database and session.
        
        Args:
            preferences: Dictionary of consent preferences by category
            user_id: User ID for authenticated users
        """
        try:
            # Get request context safely
            try:
                from streamlit.runtime.scriptrunner import get_script_run_ctx
                ctx = get_script_run_ctx()
                ip_hash = hash(getattr(ctx, 'remote_ip', 'unknown'))
                ua_hash = hash(getattr(ctx, 'user_agent', 'unknown'))
            except:
                ip_hash = hash('unknown')
                ua_hash = hash('unknown')
            
            consent_data = {
                'preferences': preferences,
                'timestamp': datetime.now().isoformat(),
                'version': st.session_state.consent_version,
                'ip_hash': ip_hash,  # Privacy-compliant IP tracking
                'user_agent_hash': ua_hash
            }
            
            # Update session state
            st.session_state.cookie_preferences = preferences
            st.session_state.consent_timestamp = datetime.now()
            st.session_state.cookie_consent_shown = True
            
            # For authenticated users, save to database
            if user_id:
                with self.db_manager.get_connection() as conn:
                    cursor = conn.cursor()
                    cursor.execute("""
                        INSERT INTO user_consent (user_id, consent_data, consent_timestamp, consent_version)
                        VALUES (%s, %s, %s, %s)
                        ON CONFLICT (user_id) DO UPDATE SET
                            consent_data = EXCLUDED.consent_data,
                            consent_timestamp = EXCLUDED.consent_timestamp,
                            consent_version = EXCLUDED.consent_version
                    """, (
                        user_id,
                        json.dumps(consent_data),
                        datetime.now(),
                        st.session_state.consent_version
                    ))
                    conn.commit()
                    
                    logger.info(f"Saved consent preferences for user {user_id}")
            else:
                # For anonymous users, store in browser local storage
                self._save_to_local_storage(consent_data)
                
        except Exception as e:
            logger.error(f"Error saving consent preferences: {e}")
            st.error("Failed to save cookie preferences. Please try again.")
    
    def _save_to_local_storage(self, consent_data: Dict[str, Any]):
        """Save consent data to browser local storage for anonymous users."""
        try:
            storage_script = f"""
            <script>
            localStorage.setItem('dubai_ai_cookie_consent', '{json.dumps(consent_data)}');
            </script>
            """
            components.html(storage_script, height=0)
        except Exception as e:
            logger.error(f"Error saving to local storage: {e}")
    
    def show_cookie_banner(self, user_id: Optional[int] = None) -> bool:
        """
        Display cookie consent banner if consent not yet given.
        
        Args:
            user_id: User ID for authenticated users
            
        Returns:
            True if consent was given, False if banner is still showing
        """
        consent_status = self.get_user_consent_status(user_id)
        
        # Check if consent was recently given (within last 30 days)
        if consent_status['timestamp']:
            if isinstance(consent_status['timestamp'], str):
                timestamp = datetime.fromisoformat(consent_status['timestamp'].replace('Z', '+00:00'))
            else:
                timestamp = consent_status['timestamp']
            
            if datetime.now() - timestamp < timedelta(days=30):
                return True  # Consent is still valid
        
        # Show consent banner
        return self._render_consent_banner()
    
    def _render_consent_banner(self) -> bool:
        """Render the cookie consent banner UI."""
        # Custom CSS for the banner - Gold & Black theme
        banner_css = """
        <style>
        .cookie-banner {
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border-top: 2px solid #D4AF37;
            color: white;
            padding: 20px;
            box-shadow: 0 -4px 20px rgba(0,0,0,0.15);
            z-index: 9999;
            border-top: 3px solid #ff6b6b;
        }
        .cookie-content {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 20px;
        }
        .cookie-text {
            flex: 1;
        }
        .cookie-title {
            font-size: 1.2em;
            font-weight: bold;
            margin-bottom: 8px;
        }
        .cookie-description {
            font-size: 0.95em;
            line-height: 1.4;
            opacity: 0.9;
        }
        .cookie-buttons {
            display: flex;
            gap: 12px;
            flex-wrap: wrap;
        }
        .cookie-btn {
            padding: 10px 20px;
            border: none;
            border-radius: 6px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            font-size: 0.9em;
        }
        .accept-all {
            background: linear-gradient(135deg, #D4AF37, #f4e5b2);
            color: #1a1a2e;
            font-weight: bold;
        }
        .accept-all:hover {
            background: linear-gradient(135deg, #f4e5b2, #D4AF37);
            transform: translateY(-1px);
            box-shadow: 0 4px 12px rgba(212, 175, 55, 0.4);
        }
        .reject-all {
            background: rgba(26, 26, 46, 0.8);
            color: rgba(255, 255, 255, 0.8);
            border: 1px solid rgba(212, 175, 55, 0.3);
        }
        .reject-all:hover {
            background: rgba(26, 26, 46, 1);
            color: white;
            border-color: #D4AF37;
            transform: translateY(-1px);
        }
        .customize {
            background: transparent;
            color: #D4AF37;
            border: 2px solid #D4AF37;
        }
        .customize:hover {
            background: rgba(212, 175, 55, 0.1);
            color: #f4e5b2;
            border-color: #f4e5b2;
        }
        @media (max-width: 768px) {
            .cookie-content {
                flex-direction: column;
                text-align: center;
            }
            .cookie-buttons {
                justify-content: center;
            }
        }
        </style>
        """
        
        st.markdown(banner_css, unsafe_allow_html=True)
        
        # Banner container
        with st.container():
            st.markdown("""
            <div class="cookie-banner">
                <div class="cookie-content">
                    <div class="cookie-text">
                        <div class="cookie-title">🍪 We use cookies to enhance your experience</div>
                        <div class="cookie-description">
                            We use essential cookies for website functionality and optional cookies for analytics, 
                            personalization, and marketing. You can customize your preferences or accept all cookies.
                        </div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        # Action buttons
        col1, col2, col3, col4 = st.columns([1, 1, 1, 2])
        
        with col1:
            if st.button("✅ Accept All", key="accept_all_cookies", help="Accept all cookie categories"):
                preferences = {cat: True for cat in self.cookie_categories.keys()}
                self.save_consent_preferences(preferences)
                st.success("All cookies accepted!")
                st.rerun()
        
        with col2:
            if st.button("❌ Reject Optional", key="reject_optional_cookies", help="Only essential cookies"):
                preferences = {
                    'essential': True,
                    'analytics': False,
                    'functional': False,
                    'marketing': False
                }
                self.save_consent_preferences(preferences)
                st.success("Only essential cookies enabled!")
                st.rerun()
        
        with col3:
            if st.button("⚙️ Customize", key="customize_cookies", help="Choose specific cookie categories"):
                st.session_state.show_cookie_preferences = True
                st.rerun()
        
        # Show detailed preferences if requested
        if getattr(st.session_state, 'show_cookie_preferences', False):
            self._render_detailed_preferences()
        
        return False  # Banner is still showing
    
    def _render_detailed_preferences(self):
        """Render detailed cookie preference selection."""
        st.markdown("---")
        st.subheader("🍪 Cookie Preferences")
        st.markdown("Choose which types of cookies you'd like to allow:")
        
        preferences = {}
        
        for category_id, category_info in self.cookie_categories.items():
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.markdown(f"""
                **{category_info['name']}**  
                {category_info['description']}
                """)
            
            with col2:
                if category_info['required']:
                    st.success("Always On")
                    preferences[category_id] = True
                else:
                    preferences[category_id] = st.toggle(
                        f"Enable {category_info['name']}", 
                        key=f"toggle_{category_id}",
                        value=category_info['enabled']
                    )
        
        # Save preferences button
        col1, col2 = st.columns([1, 1])
        
        with col1:
            if st.button("💾 Save Preferences", key="save_detailed_preferences", type="primary"):
                self.save_consent_preferences(preferences)
                st.session_state.show_cookie_preferences = False
                st.success("Cookie preferences saved!")
                st.rerun()
        
        with col2:
            if st.button("❌ Cancel", key="cancel_preferences"):
                st.session_state.show_cookie_preferences = False
                st.rerun()
    
    def show_consent_management(self, user_id: Optional[int] = None):
        """Show cookie consent management interface for user settings."""
        st.subheader("🍪 Cookie Consent Management")
        
        consent_status = self.get_user_consent_status(user_id)
        
        if consent_status['timestamp']:
            st.success(f"""
            ✅ **Cookie consent given on:** {consent_status['timestamp']}  
            **Policy version:** {consent_status['version']}  
            **Stored in:** {consent_status['source']}
            """)
        else:
            st.info("No cookie consent recorded yet.")
        
        # Current preferences
        if consent_status['preferences']:
            st.markdown("### Current Cookie Preferences")
            
            for category_id, category_info in self.cookie_categories.items():
                enabled = consent_status['preferences'].get(category_id, False)
                status_icon = "✅" if enabled else "❌"
                
                st.markdown(f"""
                **{status_icon} {category_info['name']}**: {'Enabled' if enabled else 'Disabled'}  
                *{category_info['description']}*
                """)
        
        # Update preferences
        st.markdown("### Update Cookie Preferences")
        
        new_preferences = {}
        
        for category_id, category_info in self.cookie_categories.items():
            current_value = consent_status['preferences'].get(category_id, category_info['enabled'])
            
            if category_info['required']:
                st.info(f"**{category_info['name']}**: Always enabled (required for website functionality)")
                new_preferences[category_id] = True
            else:
                new_preferences[category_id] = st.checkbox(
                    f"Enable {category_info['name']}",
                    value=current_value,
                    help=category_info['description'],
                    key=f"manage_{category_id}"
                )
        
        # Update button
        if st.button("🔄 Update Cookie Preferences", type="primary"):
            self.save_consent_preferences(new_preferences, user_id)
            st.success("Cookie preferences updated successfully!")
            st.rerun()
        
        # Withdraw consent
        st.markdown("---")
        st.markdown("### Withdraw Consent")
        st.warning("""
        **Withdrawing consent** will:
        - Disable all optional cookies
        - Clear your stored preferences
        - Show the cookie banner again on your next visit
        """)
        
        if st.button("⚠️ Withdraw All Consent", key="withdraw_consent"):
            self._withdraw_consent(user_id)
            st.success("Cookie consent withdrawn successfully!")
            st.rerun()
    
    def _withdraw_consent(self, user_id: Optional[int] = None):
        """Withdraw user consent and reset preferences."""
        try:
            # Reset session state
            st.session_state.cookie_preferences = {}
            st.session_state.consent_timestamp = None
            st.session_state.cookie_consent_shown = False
            
            if user_id:
                # Delete from database
                with self.db_manager.get_connection() as conn:
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM user_consent WHERE user_id = %s", (user_id,))
                    conn.commit()
                    
                    logger.info(f"Withdrew consent for user {user_id}")
            else:
                # Clear local storage
                clear_script = """
                <script>
                localStorage.removeItem('dubai_ai_cookie_consent');
                </script>
                """
                components.html(clear_script, height=0)
                
        except Exception as e:
            logger.error(f"Error withdrawing consent: {e}")
            st.error("Failed to withdraw consent. Please try again.")
    
    def is_category_enabled(self, category: str, user_id: Optional[int] = None) -> bool:
        """
        Check if a specific cookie category is enabled.
        
        Args:
            category: Cookie category to check
            user_id: User ID for authenticated users
            
        Returns:
            True if category is enabled, False otherwise
        """
        if category == 'essential':
            return True  # Essential cookies always enabled
        
        consent_status = self.get_user_consent_status(user_id)
        return consent_status['preferences'].get(category, False)
    
    def get_analytics_config(self, user_id: Optional[int] = None) -> Dict[str, bool]:
        """
        Get analytics configuration based on user consent.
        
        Args:
            user_id: User ID for authenticated users
            
        Returns:
            Dictionary with analytics settings
        """
        return {
            'google_analytics': self.is_category_enabled('analytics', user_id),
            'mixpanel': self.is_category_enabled('analytics', user_id),
            'hotjar': self.is_category_enabled('analytics', user_id),
            'facebook_pixel': self.is_category_enabled('marketing', user_id),
            'conversion_tracking': self.is_category_enabled('marketing', user_id)
        }


# Convenience functions for easy integration
@st.cache_resource
def get_cookie_consent_manager():
    """Get CookieConsentManager instance."""
    return CookieConsentManager()


def show_cookie_banner(user_id: Optional[int] = None) -> bool:
    """Show cookie consent banner if needed."""
    manager = get_cookie_consent_manager()
    return manager.show_cookie_banner(user_id)


def show_consent_management(user_id: Optional[int] = None):
    """Show cookie consent management interface."""
    manager = get_cookie_consent_manager()
    manager.show_consent_management(user_id)


def is_analytics_enabled(user_id: Optional[int] = None) -> bool:
    """Check if analytics cookies are enabled."""
    manager = get_cookie_consent_manager()
    return manager.is_category_enabled('analytics', user_id)


def is_marketing_enabled(user_id: Optional[int] = None) -> bool:
    """Check if marketing cookies are enabled."""
    manager = get_cookie_consent_manager()
    return manager.is_category_enabled('marketing', user_id)


def get_analytics_config(user_id: Optional[int] = None) -> Dict[str, bool]:
    """Get analytics configuration based on consent."""
    manager = get_cookie_consent_manager()
    return manager.get_analytics_config(user_id)
import streamlit as st
from typing import Optional, Dict, Any
import logging
from auth_service import get_auth_service, AuthenticationError, ValidationError

# Configure logging
logger = logging.getLogger(__name__)

# Module-level session state initialization to ensure it happens early
def _ensure_session_state_initialized():
    """Ensure session state is initialized at module level."""
    try:
        if 'authenticated' not in st.session_state:
            st.session_state.authenticated = False
        
        if 'user_data' not in st.session_state:
            st.session_state.user_data = None
        
        if 'session_token' not in st.session_state:
            st.session_state.session_token = None
        
        if 'auth_mode' not in st.session_state:
            st.session_state.auth_mode = 'login'  # 'login' or 'register'
    except Exception as e:
        # If session state is not available yet, just log and continue
        logger.warning(f"Session state not available during module initialization: {e}")

# Initialize session state early
try:
    _ensure_session_state_initialized()
except Exception:
    pass  # Module loading should not fail if session state is not available

class AuthUI:
    """
    Streamlit authentication UI components and session management.
    Provides registration, login, logout, and user dashboard functionality.
    """
    
    def __init__(self):
        self.auth_service = get_auth_service()
        
        # Initialize session state variables
        self._init_session_state()
    
    def _init_session_state(self):
        """Initialize authentication-related session state variables."""
        _ensure_session_state_initialized()
    
    def check_authentication(self) -> bool:
        """
        Check if user is authenticated and update session state.
        
        Returns:
            True if user is authenticated, False otherwise
        """
        try:
            # Ensure session state is initialized FIRST
            self._init_session_state()
            
            # Use safe access to session state variables
            authenticated = st.session_state.get('authenticated', False)
            session_token = st.session_state.get('session_token', None)
            
            if authenticated and session_token:
                user_data = self.auth_service.get_current_user(session_token)
                if user_data:
                    st.session_state.user_data = user_data
                    return True
                else:
                    # Token is invalid, clear authentication
                    self.logout()
                    return False
            
            return False
        except Exception as e:
            logger.error(f"Error checking authentication: {e}")
            # If there's any error, ensure session state is clean
            try:
                self._init_session_state()
                st.session_state.authenticated = False
                st.session_state.user_data = None
                st.session_state.session_token = None
            except Exception:
                pass  # If we can't clear state, just return False
            return False
    
    def login(self, email: str, password: str) -> tuple[bool, str]:
        """
        Handle user login.
        
        Args:
            email: User's email
            password: User's password
            
        Returns:
            Tuple of (success, message)
        """
        try:
            # Ensure session state is initialized
            self._init_session_state()
            
            success, message, user_data = self.auth_service.login_user(email, password)
            
            if success and user_data:
                # Update session state
                st.session_state.authenticated = True
                st.session_state.user_data = user_data
                st.session_state.session_token = user_data['session_token']
                
                logger.info(f"User logged in via UI: {email}")
                return True, message
            else:
                return False, message
                
        except Exception as e:
            logger.error(f"Login error in UI: {e}")
            return False, "Login failed. Please try again."
    
    def register(self, email: str, password: str, confirm_password: str, 
                first_name: str = "", last_name: str = "",
                terms_accepted: bool = False, privacy_accepted: bool = False) -> tuple[bool, str]:
        """
        Handle user registration.
        
        Args:
            email: User's email
            password: User's password
            confirm_password: Password confirmation
            first_name: User's first name
            last_name: User's last name
            
        Returns:
            Tuple of (success, message)
        """
        try:
            # Ensure session state is initialized
            self._init_session_state()
            
            # Validate password confirmation
            if password != confirm_password:
                return False, "Passwords do not match"
            
            # Clean up names (optional fields)
            first_name = first_name.strip() if first_name else None
            last_name = last_name.strip() if last_name else None
            
            success, message, user_id = self.auth_service.register_user(
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name,
                require_verification=False,  # For simplicity, not requiring email verification
                terms_accepted=terms_accepted,
                privacy_accepted=privacy_accepted
            )
            
            if success:
                logger.info(f"User registered via UI: {email}")
                # Automatically log in the user after successful registration
                login_success, login_message = self.login(email, password)
                if login_success:
                    return True, "Account created and logged in successfully!"
                else:
                    return True, "Account created successfully. Please log in."
            else:
                return False, message
                
        except Exception as e:
            logger.error(f"Registration error in UI: {e}")
            return False, "Registration failed. Please try again."
    
    def logout(self):
        """Handle user logout."""
        try:
            # Ensure session state is initialized
            self._init_session_state()
            
            if hasattr(st.session_state, 'session_token') and st.session_state.session_token:
                self.auth_service.logout_user(st.session_state.session_token)
            
            # Clear session state
            st.session_state.authenticated = False
            st.session_state.user_data = None
            st.session_state.session_token = None
            
            logger.info("User logged out via UI")
            
        except Exception as e:
            logger.error(f"Logout error in UI: {e}")
    
    def render_login_form(self, form_key_suffix: str = "") -> bool:
        """
        Render login form and handle submission.
        
        Args:
            form_key_suffix: Optional suffix to make form key unique
        
        Returns:
            True if login was successful, False otherwise
        """
        st.subheader("🔐 Login to Your Account")
        
        form_key = f"login_form{form_key_suffix}"
        with st.form(form_key):
            email = st.text_input("Email Address", placeholder="your.email@example.com")
            password = st.text_input("Password", type="password")
            
            col1, col2 = st.columns(2)
            with col1:
                login_clicked = st.form_submit_button("Login", type="primary", use_container_width=True)
            with col2:
                register_switch = st.form_submit_button("Create Account", use_container_width=True)
            
            if register_switch:
                self._init_session_state()  # Ensure initialized before setting
                st.session_state.auth_mode = 'register'
                st.rerun()
            
            if login_clicked:
                if not email or not password:
                    st.error("Please enter both email and password")
                    return False
                
                with st.spinner("Logging in..."):
                    success, message = self.login(email, password)
                
                if success:
                    st.success(message)
                    st.rerun()  # Refresh to show authenticated state
                    return True
                else:
                    st.error(message)
                    return False
        
        return False
    
    def render_registration_form(self, form_key_suffix: str = "") -> bool:
        """
        Render registration form and handle submission.
        
        Args:
            form_key_suffix: Optional suffix to make form key unique
        
        Returns:
            True if registration was successful, False otherwise
        """
        st.subheader("📝 Create Your Account")
        
        form_key = f"registration_form{form_key_suffix}"
        with st.form(form_key):
            col1, col2 = st.columns(2)
            with col1:
                first_name = st.text_input("First Name (Optional)")
            with col2:
                last_name = st.text_input("Last Name (Optional)")
            
            email = st.text_input("Email Address", placeholder="your.email@example.com")
            password = st.text_input("Password", type="password", 
                                   help="At least 8 characters with uppercase, lowercase, digit, and special character")
            confirm_password = st.text_input("Confirm Password", type="password")
            
            # Legal acceptance section
            st.markdown("### 📋 Legal Agreement")
            st.markdown("""
            By creating an account, you agree to our legal terms and policies. 
            Please review and accept the following:
            """)
            
            # Individual acceptance checkboxes for better compliance
            terms_accepted = st.checkbox(
                "I have read and agree to the Terms of Service", 
                help="Review our Terms of Service that govern use of Dubai AI Agent"
            )
            privacy_accepted = st.checkbox(
                "I have read and agree to the Privacy Policy", 
                help="Review our Privacy Policy explaining how we handle your personal data"
            )
            
            # Note about legal documents (links removed from form to fix Streamlit error)
            st.caption("💡 Legal documents are available in the footer below")
            
            col1, col2 = st.columns(2)
            with col1:
                register_clicked = st.form_submit_button("Create Account", type="primary", use_container_width=True)
            with col2:
                login_switch = st.form_submit_button("Back to Login", use_container_width=True)
            
            if login_switch:
                self._init_session_state()  # Ensure initialized before setting
                st.session_state.auth_mode = 'login'
                st.rerun()
            
            if register_clicked:
                if not email or not password or not confirm_password:
                    st.error("Please fill in all required fields")
                    return False
                
                if not terms_accepted or not privacy_accepted:
                    st.error("Please accept both the Terms of Service and Privacy Policy to continue")
                    return False
                
                with st.spinner("Creating account..."):
                    success, message = self.register(
                        email, password, confirm_password, first_name, last_name,
                        terms_accepted=terms_accepted, privacy_accepted=privacy_accepted
                    )
                
                if success:
                    st.success(message)
                    st.rerun()  # Refresh to show authenticated state
                    return True
                else:
                    st.error(message)
                    return False
        
        # Handle legal page display if requested
        if hasattr(st.session_state, 'show_legal_page') and st.session_state.show_legal_page:
            self._show_legal_page_modal()
        
        return False
    
    def _show_legal_page_modal(self):
        """Display legal page in modal format."""
        try:
            from legal_pages import get_legal_pages
            
            legal_pages = get_legal_pages()
            page_type = st.session_state.show_legal_page
            
            with st.container():
                if page_type == 'terms':
                    legal_pages.show_terms_of_service()
                elif page_type == 'privacy':
                    legal_pages.show_privacy_policy()
                elif page_type == 'cookies':
                    legal_pages.show_cookie_policy()
                
                if st.button("✖️ Close", key="close_legal_modal"):
                    if 'show_legal_page' in st.session_state:
                        del st.session_state.show_legal_page
                    st.rerun()
                    
        except ImportError:
            st.error("Legal pages module not available")
            if 'show_legal_page' in st.session_state:
                del st.session_state.show_legal_page
    
    def _show_privacy_dashboard(self):
        """Display privacy dashboard with data management features."""
        try:
            from gdpr_compliance import show_privacy_dashboard
            
            # Create a modal-like container
            with st.container():
                st.markdown("---")
                
                # Header with close button
                col1, col2 = st.columns([4, 1])
                with col1:
                    st.title("🔒 Privacy Dashboard")
                with col2:
                    if st.button("✖️ Close", key="close_privacy_dashboard"):
                        if 'show_privacy_dashboard' in st.session_state:
                            del st.session_state.show_privacy_dashboard
                        if 'privacy_tab' in st.session_state:
                            del st.session_state.privacy_tab
                        st.rerun()
                
                # Show the privacy dashboard
                show_privacy_dashboard()
                
        except ImportError:
            st.error("Privacy dashboard not available")
            if 'show_privacy_dashboard' in st.session_state:
                del st.session_state.show_privacy_dashboard
    
    def render_user_dashboard(self):
        """Render user dashboard/profile section."""
        # Ensure session state is initialized
        self._init_session_state()
        
        if not st.session_state.user_data:
            return
        
        user = st.session_state.user_data
        
        st.subheader("👤 Your Account")
        
        # User info display
        col1, col2 = st.columns([3, 1])
        
        with col1:
            full_name = ""
            if user.get('first_name'):
                full_name += user['first_name']
            if user.get('last_name'):
                full_name += f" {user['last_name']}"
            
            if full_name.strip():
                st.write(f"**Name:** {full_name}")
            
            st.write(f"**Email:** {user['email']}")
            
            if user.get('is_verified'):
                st.write("**Status:** ✅ Verified")
            else:
                st.write("**Status:** ⚠️ Unverified")
            
            if user.get('created_at'):
                st.write(f"**Member since:** {user['created_at'].strftime('%B %Y')}")
        
        with col2:
            if st.button("Logout", type="secondary", use_container_width=True):
                self.logout()
                st.rerun()
        
        st.divider()
        
        # Account settings
        with st.expander("⚙️ Account Settings"):
            st.write("**Change Password**")
            
            with st.form("change_password_form"):
                current_password = st.text_input("Current Password", type="password")
                new_password = st.text_input("New Password", type="password")
                confirm_new_password = st.text_input("Confirm New Password", type="password")
                
                if st.form_submit_button("Change Password"):
                    if not current_password or not new_password or not confirm_new_password:
                        st.error("Please fill in all password fields")
                    elif new_password != confirm_new_password:
                        st.error("New passwords do not match")
                    else:
                        with st.spinner("Changing password..."):
                            success, message = self.auth_service.change_password(
                                user['id'], current_password, new_password
                            )
                        
                        if success:
                            st.success(message)
                        else:
                            st.error(message)
            
        # Privacy and data management
        with st.expander("🔒 Privacy & Data Management"):
            st.markdown("**Manage your personal data and privacy settings:**")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("📥 Export My Data", help="Download all your personal data", use_container_width=True):
                    st.session_state.show_privacy_dashboard = True
                    st.session_state.privacy_tab = "export"
                    st.rerun()
                    
                if st.button("🍪 Cookie Preferences", help="Manage cookie consent", use_container_width=True):
                    st.session_state.show_privacy_dashboard = True
                    st.session_state.privacy_tab = "cookies"
                    st.rerun()
            
            with col2:
                if st.button("📋 Legal Documents", help="View legal policies", use_container_width=True):
                    st.session_state.show_privacy_dashboard = True
                    st.session_state.privacy_tab = "legal"
                    st.rerun()
                    
                if st.button("🗑️ Delete Account", help="Permanently delete your account", type="secondary", use_container_width=True):
                    st.session_state.show_privacy_dashboard = True
                    st.session_state.privacy_tab = "delete"
                    st.rerun()
        
        # Show privacy dashboard if requested
        if getattr(st.session_state, 'show_privacy_dashboard', False):
            self._show_privacy_dashboard()
    
    def render_auth_section(self, context: str = ""):
        """
        Render the complete authentication section.
        This is the main method to call in the sidebar or main app.
        
        Args:
            context: Optional context string to ensure unique form keys (e.g., "sidebar", "main")
        """
        # Ensure session state is initialized first
        self._init_session_state()
        
        # Check current authentication status
        is_authenticated = self.check_authentication()
        
        if is_authenticated:
            # Show user dashboard
            self.render_user_dashboard()
        else:
            # Create form key suffix based on context
            form_suffix = f"_{context}" if context else ""
            
            # Show login or registration form based on mode
            if st.session_state.auth_mode == 'login':
                self.render_login_form(form_key_suffix=form_suffix)
            else:
                self.render_registration_form(form_key_suffix=form_suffix)
    
    def get_current_user(self) -> Optional[Dict[str, Any]]:
        """
        Get current authenticated user data.
        
        Returns:
            User data dictionary or None if not authenticated
        """
        if self.check_authentication():
            return st.session_state.user_data
        return None
    
    def is_authenticated(self) -> bool:
        """
        Check if user is currently authenticated.
        
        Returns:
            True if authenticated, False otherwise
        """
        return self.check_authentication()
    
    def require_authentication(self, redirect_message: str = "Please log in to access this feature."):
        """
        Decorator-like function to require authentication for a feature.
        
        Args:
            redirect_message: Message to show if not authenticated
            
        Returns:
            True if authenticated, False if not (and shows message)
        """
        if not self.is_authenticated():
            st.warning(redirect_message)
            return False
        return True

# Authentication decorator function
def require_auth(func):
    """
    Decorator to require authentication for Streamlit functions.
    
    Usage:
        @require_auth
        def my_protected_function():
            # This function requires authentication
            pass
    """
    def wrapper(*args, **kwargs):
        auth_ui = get_auth_ui()
        if auth_ui.is_authenticated():
            return func(*args, **kwargs)
        else:
            st.warning("Please log in to access this feature.")
            return None
    return wrapper

# Global auth UI instance
_auth_ui = None

def get_auth_ui() -> AuthUI:
    """
    Get global auth UI instance (singleton pattern).
    
    Returns:
        AuthUI instance
    """
    global _auth_ui
    if _auth_ui is None:
        _auth_ui = AuthUI()
    
    # Ensure session state is always initialized when getting auth UI
    try:
        _auth_ui._init_session_state()
    except Exception as e:
        # If there's an error initializing session state, try creating a new instance
        logger.error(f"Error initializing session state in get_auth_ui: {e}")
        _auth_ui = AuthUI()
    
    return _auth_ui

# Utility functions for easy integration
def init_auth() -> AuthUI:
    """Initialize authentication system and return AuthUI instance."""
    return get_auth_ui()

def get_current_user() -> Optional[Dict[str, Any]]:
    """Get current authenticated user or None."""
    try:
        auth_ui = get_auth_ui()
        return auth_ui.get_current_user()
    except Exception as e:
        logger.error(f"Error getting current user: {e}")
        return None

def is_user_authenticated() -> bool:
    """Check if user is authenticated."""
    try:
        auth_ui = get_auth_ui()
        return auth_ui.is_authenticated()
    except Exception as e:
        logger.error(f"Error checking authentication: {e}")
        return False

def render_auth_sidebar():
    """Render authentication UI in sidebar."""
    try:
        auth_ui = get_auth_ui()
        with st.sidebar:
            st.header("🔐 Account")
            auth_ui.render_auth_section()
    except Exception as e:
        logger.error(f"Error rendering auth sidebar: {e}")
        with st.sidebar:
            st.header("🔐 Account")
            st.error("Authentication system temporarily unavailable")

def logout_user():
    """Logout current user."""
    try:
        auth_ui = get_auth_ui()
        auth_ui.logout()
    except Exception as e:
        logger.error(f"Error during logout: {e}")
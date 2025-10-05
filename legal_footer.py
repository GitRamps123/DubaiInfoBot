"""
Legal Footer Component for Dubai AI Agent
Provides navigation to legal pages and compliance information.
"""

import streamlit as st
from datetime import datetime


def show_legal_footer():
    """Display comprehensive legal footer with links and compliance information."""
    
    # Footer styling - Compact gold & black theme
    footer_css = """
    <style>
    .legal-footer {
        background-color: rgba(26, 26, 46, 0.3);
        padding: 15px 20px;
        margin-top: 30px;
        border-top: 1px solid rgba(212, 175, 55, 0.3);
        color: rgba(255, 255, 255, 0.7);
        font-size: 0.85em;
    }
    .footer-section {
        margin-bottom: 12px;
    }
    .footer-title {
        font-weight: bold;
        color: #D4AF37;
        margin-bottom: 8px;
        font-size: 0.95em;
    }
    .footer-links {
        list-style: none;
        padding: 0;
        margin: 0;
    }
    .footer-links li {
        margin-bottom: 3px;
    }
    .footer-links a {
        color: #D4AF37;
        text-decoration: none;
        font-size: 0.9em;
    }
    .footer-links a:hover {
        color: #f4e5b2;
        text-decoration: underline;
    }
    
    /* Style Streamlit buttons in footer as gold links - high specificity */
    div[data-testid="column"] .stButton > button[kind="secondary"],
    div[data-testid="column"] button[kind="secondary"],
    .footer-links-section .stButton > button,
    .footer-links-section button {
        color: #D4AF37 !important;
        background-color: transparent !important;
        border: 1px solid transparent !important;
        padding: 4px 8px !important;
        font-size: 0.9em !important;
        text-align: left !important;
        font-weight: normal !important;
    }
    
    div[data-testid="column"] .stButton > button[kind="secondary"]:hover,
    div[data-testid="column"] button[kind="secondary"]:hover,
    .footer-links-section .stButton > button:hover,
    .footer-links-section button:hover {
        color: #f4e5b2 !important;
        background-color: rgba(212, 175, 55, 0.1) !important;
        border-color: rgba(212, 175, 55, 0.3) !important;
    }
    
    /* Also style footer bottom link */
    .footer-bottom a {
        color: #D4AF37 !important;
        text-decoration: none;
    }
    
    .footer-bottom a:hover {
        color: #f4e5b2 !important;
        text-decoration: underline;
    }
    
    .footer-bottom {
        border-top: 1px solid rgba(212, 175, 55, 0.2);
        padding-top: 10px;
        margin-top: 15px;
        text-align: center;
        font-size: 0.8em;
    }
    .compliance-badges {
        display: flex;
        justify-content: center;
        gap: 10px;
        margin: 10px 0;
        flex-wrap: wrap;
    }
    .compliance-badge {
        background-color: rgba(212, 175, 55, 0.15);
        color: #D4AF37;
        padding: 4px 8px;
        border-radius: 8px;
        font-size: 0.75em;
        font-weight: 500;
        border: 1px solid rgba(212, 175, 55, 0.3);
    }
    @media (max-width: 768px) {
        .legal-footer {
            padding: 12px 15px;
        }
        .compliance-badges {
            flex-direction: column;
            align-items: center;
        }
    }
    </style>
    """
    
    st.markdown(footer_css, unsafe_allow_html=True)
    
    # Footer content
    st.markdown("""
    <div class="legal-footer">
        <div class="footer-section">
            <div class="footer-title">🌆 Dubai AI Agent</div>
            <p>Your intelligent travel companion for exploring Dubai. Get personalized recommendations, custom itineraries, and insider tips powered by AI.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Marker div to scope button styling
    st.markdown('<div class="footer-links-section">', unsafe_allow_html=True)
    
    # Legal links section
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("**📋 Legal**")
        if st.button("Privacy Policy", key="footer_privacy", help="How we handle your personal data"):
            st.session_state.show_legal_page = "privacy"
            st.rerun()
        
        if st.button("Terms of Service", key="footer_terms", help="Rules and conditions for using our service"):
            st.session_state.show_legal_page = "terms"
            st.rerun()
    
    with col2:
        st.markdown("**🍪 Privacy**")
        if st.button("Cookie Policy", key="footer_cookies", help="Information about cookies and tracking"):
            st.session_state.show_legal_page = "cookies"
            st.rerun()
        
        if st.button("Refund Policy", key="footer_refund", help="Subscription cancellation and refund terms"):
            st.session_state.show_legal_page = "refund"
            st.rerun()
    
    with col3:
        st.markdown("**🔒 Your Data**")
        if st.button("Privacy Dashboard", key="footer_privacy_dashboard", help="Manage your personal data"):
            st.session_state.show_privacy_dashboard = True
            st.rerun()
        
        if st.button("Cookie Preferences", key="footer_cookie_prefs", help="Update your cookie consent"):
            st.session_state.show_cookie_preferences = True
            st.rerun()
    
    with col4:
        st.markdown("**📞 Support**")
        st.markdown("**Email:** support@dubaiaiagent.com")
        st.markdown("**Privacy:** privacy@dubaiaiagent.com")
    
    # Close footer-links-section div
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Compliance badges
    st.markdown("""
    <div class="compliance-badges">
        <span class="compliance-badge">🇪🇺 GDPR Compliant</span>
        <span class="compliance-badge">🇺🇸 CCPA Compliant</span>
        <span class="compliance-badge">🔒 SSL Secured</span>
        <span class="compliance-badge">💳 PCI DSS</span>
    </div>
    """, unsafe_allow_html=True)
    
    # Footer bottom
    current_year = datetime.now().year
    st.markdown(f"""
    <div class="footer-bottom">
        <p>© {current_year} Dubai AI Agent. All rights reserved. | Made with ❤️ for Dubai travelers</p>
        <p>
            <small>
                This service is operated in compliance with international data protection regulations including GDPR and CCPA. 
                Your privacy is important to us - review our 
                <a href="#" onclick="window.scrollTo(0,0)">Privacy Policy</a> for details.
            </small>
        </p>
    </div>
    """, unsafe_allow_html=True)


def show_legal_page_modal():
    """Show legal page in modal format based on session state."""
    if not hasattr(st.session_state, 'show_legal_page') or not st.session_state.show_legal_page:
        return
    
    try:
        from legal_pages import get_legal_pages
        
        legal_pages = get_legal_pages()
        page_type = st.session_state.show_legal_page
        
        # Modal container with styling
        modal_css = """
        <style>
        .legal-modal {
            background-color: white;
            border: 2px solid #007bff;
            border-radius: 10px;
            padding: 20px;
            margin: 20px 0;
            box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        }
        </style>
        """
        st.markdown(modal_css, unsafe_allow_html=True)
        
        with st.container():
            # Header with close button
            col1, col2 = st.columns([5, 1])
            with col2:
                if st.button("✖️ Close", key="close_legal_modal_footer"):
                    if 'show_legal_page' in st.session_state:
                        del st.session_state.show_legal_page
                    st.rerun()
            
            # Show the requested legal page
            if page_type == 'terms':
                legal_pages.show_terms_of_service()
            elif page_type == 'privacy':
                legal_pages.show_privacy_policy()
            elif page_type == 'cookies':
                legal_pages.show_cookie_policy()
            elif page_type == 'refund':
                legal_pages.show_refund_policy()
            else:
                legal_pages.show_legal_menu()
                
    except ImportError:
        st.error("Legal pages module not available")
        if 'show_legal_page' in st.session_state:
            del st.session_state.show_legal_page


def show_cookie_preferences_modal():
    """Show cookie preferences modal."""
    if not hasattr(st.session_state, 'show_cookie_preferences') or not st.session_state.show_cookie_preferences:
        return
    
    try:
        from cookie_consent import show_consent_management
        from auth_ui import get_current_user
        
        with st.container():
            st.markdown("---")
            
            # Header with close button
            col1, col2 = st.columns([5, 1])
            with col1:
                st.title("🍪 Cookie Preferences")
            with col2:
                if st.button("✖️ Close", key="close_cookie_modal_footer"):
                    if 'show_cookie_preferences' in st.session_state:
                        del st.session_state.show_cookie_preferences
                    st.rerun()
            
            # Show cookie management interface
            current_user = get_current_user()
            user_id = current_user['user_id'] if current_user else None
            show_consent_management(user_id)
            
    except ImportError:
        st.error("Cookie consent module not available")
        if 'show_cookie_preferences' in st.session_state:
            del st.session_state.show_cookie_preferences


def show_privacy_dashboard_modal():
    """Show privacy dashboard modal."""
    if not hasattr(st.session_state, 'show_privacy_dashboard') or not st.session_state.show_privacy_dashboard:
        return
    
    try:
        from gdpr_compliance import show_privacy_dashboard
        
        with st.container():
            st.markdown("---")
            
            # Header with close button
            col1, col2 = st.columns([5, 1])
            with col1:
                st.title("🔒 Privacy Dashboard")
            with col2:
                if st.button("✖️ Close", key="close_privacy_modal_footer"):
                    if 'show_privacy_dashboard' in st.session_state:
                        del st.session_state.show_privacy_dashboard
                    st.rerun()
            
            # Show privacy dashboard
            show_privacy_dashboard()
            
    except ImportError:
        st.error("Privacy dashboard not available")
        if 'show_privacy_dashboard' in st.session_state:
            del st.session_state.show_privacy_dashboard


def handle_footer_modals():
    """Handle all footer-triggered modals in one place."""
    show_legal_page_modal()
    show_cookie_preferences_modal()
    show_privacy_dashboard_modal()


# Convenience function for easy integration
def render_legal_footer_with_modals():
    """Render the complete legal footer with modal handling."""
    show_legal_footer()
    handle_footer_modals()
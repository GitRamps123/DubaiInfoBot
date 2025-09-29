"""
Legal Pages Module for Dubai AI Agent
Provides comprehensive legal content and compliance features for the SaaS application.
"""

import streamlit as st
from datetime import datetime
from typing import Dict, Any


class LegalPages:
    """
    Legal pages and compliance content for Dubai AI Agent.
    Provides professionally written legal documents for production SaaS application.
    """
    
    def __init__(self):
        self.company_name = "Dubai AI Agent"
        self.company_email = "support@dubaiaiagent.com"
        self.company_address = "Dubai, United Arab Emirates"
        self.last_updated = "September 29, 2025"
        self.website_url = "https://dubaiaiagent.com"
    
    def show_privacy_policy(self):
        """Display comprehensive privacy policy page."""
        st.title("🔒 Privacy Policy")
        st.markdown(f"*Last updated: {self.last_updated}*")
        
        st.markdown(f"""
        ## Introduction
        
        {self.company_name} ("we," "our," or "us") respects your privacy and is committed to protecting your personal data. This Privacy Policy explains how we collect, use, process, and safeguard your information when you use our AI-powered Dubai travel planning service.
        
        ## Information We Collect
        
        ### Personal Information
        When you register for our service, we collect:
        - **Account Information**: Email address, name, password (encrypted)
        - **Profile Data**: Travel preferences, family size, budget ranges
        - **Communication Data**: Messages with our AI agent, support inquiries
        
        ### Payment Information
        For premium subscriptions, we collect:
        - **Billing Information**: Credit card details, billing address
        - **Transaction Data**: Payment history, subscription status
        - **Note**: Payment data is processed securely through Stripe and is not stored on our servers
        
        ### Usage Information
        We automatically collect:
        - **Technical Data**: IP address, browser type, device information
        - **Usage Analytics**: Pages visited, features used, session duration
        - **Location Data**: General location for travel recommendations (with consent)
        
        ### Cookies and Tracking
        We use cookies and similar technologies to:
        - Maintain your login session
        - Remember your preferences
        - Analyze website usage and improve our service
        - Provide personalized recommendations
        
        ## How We Use Your Information
        
        We process your personal data for the following purposes:
        
        ### Service Delivery
        - Provide personalized Dubai travel recommendations
        - Generate custom itineraries based on your preferences
        - Process subscription payments and manage your account
        - Send important service-related communications
        
        ### Service Improvement
        - Analyze usage patterns to enhance our AI algorithms
        - Develop new features and improve existing ones
        - Conduct research and analytics for service optimization
        
        ### Legal and Business Operations
        - Comply with legal obligations and regulations
        - Prevent fraud and ensure platform security
        - Resolve disputes and enforce our terms of service
        
        ## Legal Basis for Processing (GDPR)
        
        We process your personal data based on:
        - **Contract Performance**: Processing necessary for service delivery
        - **Legitimate Interest**: Service improvement and security
        - **Consent**: Marketing communications and optional features
        - **Legal Obligation**: Compliance with applicable laws
        
        ## Data Sharing and Third Parties
        
        We may share your information with:
        
        ### Service Providers
        - **Stripe**: Payment processing (PCI DSS compliant)
        - **Cloud Hosting**: Secure data storage and infrastructure
        - **Analytics Services**: Usage analytics and service improvement
        
        ### Business Partners
        - **Hotel Booking Partners**: Affiliate programs for accommodation
        - **Travel Services**: Verified partners for tour bookings
        
        ### Legal Requirements
        We may disclose information when required by law or to:
        - Respond to legal processes or government requests
        - Protect our rights, property, or safety
        - Prevent fraud or illegal activities
        
        ## International Data Transfers
        
        Your data may be transferred to and processed in countries outside your residence. We ensure appropriate safeguards are in place, including:
        - Standard contractual clauses approved by relevant authorities
        - Adequacy decisions by competent data protection authorities
        - Other legally recognized transfer mechanisms
        
        ## Data Retention
        
        We retain your personal data for as long as necessary to:
        - Provide our services to you
        - Comply with legal obligations
        - Resolve disputes and enforce agreements
        
        **Specific retention periods:**
        - **Account Data**: Retained while your account is active
        - **Payment Data**: 7 years for tax and accounting purposes
        - **Usage Analytics**: 2 years for service improvement
        - **Marketing Data**: Until you withdraw consent
        
        ## Your Privacy Rights
        
        Under applicable data protection laws (including GDPR and CCPA), you have the following rights:
        
        ### Access and Portability
        - Request a copy of your personal data
        - Download your data in a machine-readable format
        
        ### Correction and Updates
        - Update or correct inaccurate personal information
        - Complete incomplete data
        
        ### Deletion (Right to be Forgotten)
        - Request deletion of your personal data
        - Permanent account closure with data removal
        
        ### Processing Restrictions
        - Limit how we process your personal data
        - Object to processing based on legitimate interests
        
        ### Withdrawal of Consent
        - Withdraw consent for marketing communications
        - Opt-out of optional data processing activities
        
        **To exercise your rights**, contact us at {self.company_email} or use the data management tools in your account settings.
        
        ## Data Security
        
        We implement comprehensive security measures to protect your personal data:
        
        ### Technical Safeguards
        - **Encryption**: Data encrypted in transit and at rest
        - **Access Controls**: Role-based access to personal data
        - **Regular Audits**: Security assessments and vulnerability testing
        
        ### Organizational Measures
        - **Privacy Training**: Regular staff training on data protection
        - **Data Minimization**: Collect only necessary information
        - **Incident Response**: Procedures for data breach management
        
        ## Children's Privacy
        
        Our service is not intended for children under 16 years old. We do not knowingly collect personal information from children under 16. If we become aware of such collection, we will delete the information immediately.
        
        ## Changes to This Policy
        
        We may update this Privacy Policy to reflect changes in our practices or applicable laws. We will notify you of material changes by:
        - Email notification to registered users
        - Prominent notice on our website
        - In-app notification before changes take effect
        
        ## Contact Information
        
        For privacy-related questions or concerns, contact us:
        
        **Email**: {self.company_email}
        **Address**: {self.company_address}
        
        **Data Protection Officer**: privacy@dubaiaiagent.com
        
        For EU residents, you may also contact your local data protection authority if you have concerns about our data practices.
        
        ---
        
        *This Privacy Policy is effective as of {self.last_updated} and applies to all users of {self.company_name} services.*
        """)
    
    def show_terms_of_service(self):
        """Display comprehensive terms of service page."""
        st.title("📋 Terms of Service")
        st.markdown(f"*Last updated: {self.last_updated}*")
        
        st.markdown(f"""
        ## Agreement to Terms
        
        By accessing or using {self.company_name} ("the Service"), you agree to be bound by these Terms of Service ("Terms"). If you disagree with any part of these terms, you may not access the Service.
        
        ## Description of Service
        
        {self.company_name} is an AI-powered travel planning service that provides:
        - Personalized Dubai travel recommendations
        - Custom itinerary generation
        - Hotel and activity suggestions
        - Transportation planning assistance
        - Premium trip planning features (subscription-based)
        
        ## User Accounts and Registration
        
        ### Account Creation
        - You must provide accurate and complete information
        - You are responsible for maintaining account security
        - You must be at least 16 years old to create an account
        - One account per person; sharing accounts is prohibited
        
        ### Account Security
        - You are responsible for all activities under your account
        - Immediately notify us of any unauthorized use
        - Use strong passwords and enable security features
        - Do not share your login credentials with others
        
        ## Subscription and Payment Terms
        
        ### Premium Subscription
        - **Monthly Subscription**: $9.99 USD per month
        - **Promotional Pricing**: Special offers may apply for new users
        - **Auto-Renewal**: Subscriptions automatically renew unless cancelled
        - **Price Changes**: We may modify pricing with 30 days' notice
        
        ### Payment Processing
        - Payments processed securely through Stripe
        - Valid payment method required for subscription
        - Billing occurs at the start of each billing cycle
        - Failed payments may result in service suspension
        
        ### Taxes
        - Prices exclude applicable taxes and fees
        - You are responsible for all taxes and fees
        - Tax rates may vary by location
        
        ## Cancellation and Refunds
        
        ### Subscription Cancellation
        - Cancel anytime through your account settings
        - Cancellation takes effect at the end of the current billing period
        - Access to premium features continues until period ends
        - No partial refunds for unused portions of subscription periods
        
        ### Refund Policy
        - **New Users**: Full refund within 7 days of first subscription
        - **Service Issues**: Refunds considered for verified service problems
        - **Billing Errors**: Immediate refund for incorrect charges
        - **Refund Process**: Contact support at {self.company_email}
        
        ### Account Termination
        - We may terminate accounts for Terms violations
        - You may delete your account at any time
        - Data deletion follows our Privacy Policy procedures
        
        ## Acceptable Use Policy
        
        You agree to use the Service only for lawful purposes and in accordance with these Terms.
        
        ### Prohibited Uses
        You may not:
        - Use the Service for illegal activities
        - Attempt to gain unauthorized access to our systems
        - Upload malicious software or harmful content
        - Impersonate others or provide false information
        - Collect user data without permission
        - Use automated systems to access the Service excessively
        
        ### Content Guidelines
        - Be respectful in all communications
        - Do not share inappropriate or offensive content
        - Respect intellectual property rights
        - Report suspected violations to our team
        
        ## Intellectual Property Rights
        
        ### Our Intellectual Property
        - The Service and its content are owned by {self.company_name}
        - Our trademarks, logos, and brand elements are protected
        - You may not copy, modify, or distribute our content without permission
        
        ### User Content
        - You retain ownership of content you provide
        - You grant us license to use your content for service delivery
        - You are responsible for the legality of your content
        - We may remove content that violates these Terms
        
        ## AI Service Limitations
        
        ### Service Accuracy
        - AI recommendations are provided "as is"
        - We do not guarantee accuracy of all information
        - Verify important details independently
        - We are not liable for decisions based on our recommendations
        
        ### Service Availability
        - We strive for high uptime but cannot guarantee 100% availability
        - Maintenance and updates may temporarily affect service
        - Emergency maintenance may occur without advance notice
        
        ## Third-Party Services
        
        ### Affiliate Partners
        - We may earn commissions from hotel and travel bookings
        - Partner relationships do not affect our recommendations
        - You are subject to partner terms when booking through their services
        
        ### External Links
        - Our Service may contain links to third-party websites
        - We are not responsible for external content or services
        - Third-party terms and privacy policies apply to their services
        
        ## Disclaimer of Warranties
        
        THE SERVICE IS PROVIDED "AS IS" WITHOUT WARRANTIES OF ANY KIND. WE DISCLAIM ALL WARRANTIES, EXPRESS OR IMPLIED, INCLUDING:
        - MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
        - NON-INFRINGEMENT OF THIRD-PARTY RIGHTS
        - ACCURACY OR COMPLETENESS OF INFORMATION
        - UNINTERRUPTED OR ERROR-FREE SERVICE
        
        ## Limitation of Liability
        
        TO THE MAXIMUM EXTENT PERMITTED BY LAW:
        - OUR LIABILITY IS LIMITED TO THE AMOUNT YOU PAID FOR THE SERVICE
        - WE ARE NOT LIABLE FOR INDIRECT, INCIDENTAL, OR CONSEQUENTIAL DAMAGES
        - THESE LIMITATIONS APPLY EVEN IF WE HAVE BEEN ADVISED OF POTENTIAL DAMAGES
        
        ## Indemnification
        
        You agree to indemnify and hold us harmless from claims arising from:
        - Your use of the Service
        - Violation of these Terms
        - Infringement of third-party rights
        - Your content or conduct on the Service
        
        ## Governing Law and Dispute Resolution
        
        ### Applicable Law
        These Terms are governed by the laws of the United Arab Emirates.
        
        ### Dispute Resolution
        - Informal resolution preferred through direct communication
        - Mediation before formal legal proceedings
        - Disputes resolved in UAE courts if necessary
        
        ## Changes to Terms
        
        We may update these Terms to reflect:
        - Changes in our services
        - Legal or regulatory requirements
        - Business policy updates
        
        **Notice of Changes**:
        - 30 days' advance notice for material changes
        - Continued use constitutes acceptance of new terms
        - Right to cancel subscription if you disagree with changes
        
        ## Contact Information
        
        For questions about these Terms:
        
        **Email**: {self.company_email}
        **Support**: Available through your account dashboard
        **Address**: {self.company_address}
        
        ## Severability
        
        If any provision of these Terms is found to be unenforceable, the remaining provisions will remain in full force and effect.
        
        ---
        
        *These Terms of Service are effective as of {self.last_updated} and govern your use of {self.company_name} services.*
        """)
    
    def show_cookie_policy(self):
        """Display comprehensive cookie policy page."""
        st.title("🍪 Cookie Policy")
        st.markdown(f"*Last updated: {self.last_updated}*")
        
        st.markdown(f"""
        ## What Are Cookies?
        
        Cookies are small text files that are placed on your device when you visit our website. They help us provide you with a better experience by remembering your preferences and analyzing how you use our service.
        
        ## Types of Cookies We Use
        
        ### Essential Cookies (Always Active)
        These cookies are necessary for the website to function properly and cannot be disabled.
        
        **Session Management**
        - User authentication and login status
        - Shopping cart and form data
        - Security and fraud prevention
        
        **Technical Cookies**
        - Website functionality and navigation
        - Load balancing and performance
        - Error detection and debugging
        
        ### Performance and Analytics Cookies
        These cookies help us understand how visitors interact with our website.
        
        **Usage Analytics**
        - Page views and user journeys
        - Feature usage and engagement metrics
        - Service performance monitoring
        
        **A/B Testing**
        - Testing different website versions
        - Optimizing user experience
        - Feature effectiveness measurement
        
        ### Functionality Cookies
        These cookies enhance your experience by remembering your preferences.
        
        **Personalization**
        - Language and region preferences
        - Travel interests and budget ranges
        - Display settings and customizations
        
        **User Preferences**
        - Saved search criteria
        - Notification settings
        - Interface customizations
        
        ### Marketing and Advertising Cookies
        These cookies are used to deliver relevant advertisements and track marketing effectiveness.
        
        **Advertising**
        - Targeted advertisement delivery
        - Conversion tracking for affiliate partnerships
        - Marketing campaign effectiveness
        
        **Social Media Integration**
        - Social media sharing functionality
        - Social login options
        - Content sharing tracking
        
        ## Third-Party Cookies
        
        We use selected third-party services that may place cookies on your device:
        
        ### Analytics Services
        - **Google Analytics**: Website usage analytics
        - **Hotjar**: User behavior analysis
        - **Mixpanel**: Event tracking and user engagement
        
        ### Payment Processing
        - **Stripe**: Secure payment processing
        - **PayPal**: Alternative payment options
        
        ### Marketing Partners
        - **Facebook Pixel**: Social media advertising
        - **Google Ads**: Search and display advertising
        - **Affiliate Networks**: Partner referral tracking
        
        ## Cookie Consent Management
        
        ### Your Choices
        You have control over how cookies are used on our website:
        
        **Essential Cookies**: Always active (required for service functionality)
        **Optional Cookies**: You can accept or decline these categories:
        - Performance and Analytics
        - Functionality and Personalization
        - Marketing and Advertising
        
        ### Managing Your Preferences
        - Use our cookie consent banner when you first visit
        - Update preferences anytime in your account settings
        - Use browser settings to block or delete cookies
        - Contact us for assistance with cookie management
        
        ## Browser Cookie Controls
        
        Most web browsers allow you to control cookies through their settings:
        
        ### Chrome
        1. Settings → Privacy and Security → Cookies and other site data
        2. Choose your preferred cookie settings
        3. Manage exceptions for specific sites
        
        ### Firefox
        1. Settings → Privacy & Security → Cookies and Site Data
        2. Select cookie acceptance preferences
        3. Manage individual site permissions
        
        ### Safari
        1. Preferences → Privacy → Cookies and website data
        2. Choose cookie blocking preferences
        3. Manage website data storage
        
        ### Edge
        1. Settings → Cookies and site permissions → Cookies and site data
        2. Configure cookie settings
        3. Manage site-specific permissions
        
        ## Impact of Disabling Cookies
        
        ### Essential Cookies
        Disabling essential cookies will affect core functionality:
        - Unable to log in to your account
        - Lost shopping cart and form data
        - Reduced security protections
        
        ### Optional Cookies
        Disabling optional cookies may result in:
        - Less personalized experience
        - Repeated preference settings
        - Generic content recommendations
        - Difficulty tracking service improvements
        
        ## Cookie Data Protection
        
        ### Security Measures
        - Cookies are transmitted securely using HTTPS
        - Sensitive data is never stored in cookies
        - Regular security audits of cookie practices
        - Compliance with data protection regulations
        
        ### Data Retention
        - Session cookies expire when you close your browser
        - Persistent cookies have defined expiration dates
        - Cookie data is regularly cleaned and updated
        - You can delete cookies at any time
        
        ## Children's Privacy
        
        We do not knowingly collect cookies from children under 16. If you are under 16, please have a parent or guardian review and manage your cookie preferences.
        
        ## Updates to This Policy
        
        We may update this Cookie Policy to reflect:
        - Changes in cookie technology
        - New features and services
        - Legal and regulatory requirements
        
        When we make significant changes, we will:
        - Update the "Last Updated" date
        - Notify you through email or website notice
        - Request new consent if required by law
        
        ## Contact Us
        
        For questions about our use of cookies or this policy:
        
        **Email**: {self.company_email}
        **Privacy Officer**: privacy@dubaiaiagent.com
        **Address**: {self.company_address}
        
        ## International Considerations
        
        ### GDPR (European Union)
        - Cookie consent required before non-essential cookies
        - Right to withdraw consent at any time
        - Clear information about cookie purposes
        
        ### CCPA (California)
        - Right to know about information collection
        - Right to delete personal information
        - Right to opt-out of sale of personal information
        
        ---
        
        *This Cookie Policy explains how {self.company_name} uses cookies and similar technologies. Last updated: {self.last_updated}*
        """)
    
    def show_refund_policy(self):
        """Display comprehensive refund policy page."""
        st.title("💰 Refund Policy")
        st.markdown(f"*Last updated: {self.last_updated}*")
        
        st.markdown(f"""
        ## Our Commitment to Customer Satisfaction
        
        At {self.company_name}, we strive to provide exceptional AI-powered travel planning services. This Refund Policy outlines the circumstances under which refunds may be issued and the process for requesting them.
        
        ## Subscription Refund Eligibility
        
        ### New Customer Guarantee
        **7-Day Money-Back Guarantee**
        - Available to first-time subscribers only
        - Full refund if cancelled within 7 days of initial subscription
        - Must not have used more than 50% of premium features
        - Refund processed to original payment method
        
        ### Service Issues
        **Technical Problems**
        - Service unavailable for more than 24 consecutive hours
        - Significant feature malfunctions affecting service use
        - Data loss due to our technical failures
        - Security breaches affecting your account
        
        **Quality Issues**
        - Verified failure to deliver core service features
        - Substantial deviation from advertised capabilities
        - Consistent AI recommendation inaccuracies
        
        ### Billing Errors
        **Incorrect Charges**
        - Double billing or duplicate charges
        - Wrong subscription tier charged
        - Charges after successful cancellation
        - Currency conversion errors
        
        ## Non-Refundable Circumstances
        
        ### Normal Service Use
        - Change of mind after the guarantee period
        - Dissatisfaction with AI recommendations
        - Travel plan changes or cancellations
        - Unused subscription time (partial periods)
        
        ### Policy Violations
        - Account terminated for Terms of Service violations
        - Fraudulent or abusive behavior
        - Chargebacks or payment disputes
        - Multiple refund requests (abuse of policy)
        
        ### External Factors
        - Third-party service failures (hotels, airlines)
        - Travel restrictions or government regulations
        - Natural disasters or force majeure events
        - Personal circumstances preventing travel
        
        ## Refund Process and Timeline
        
        ### How to Request a Refund
        
        **Step 1: Contact Support**
        - Email: {self.company_email}
        - Subject line: "Refund Request - [Your Account Email]"
        - Include reason for refund request
        - Provide any relevant details or documentation
        
        **Step 2: Review Process**
        - Initial response within 2 business days
        - Review of refund eligibility
        - May request additional information
        - Decision communicated via email
        
        **Step 3: Refund Processing**
        - Approved refunds processed within 5-7 business days
        - Refunded to original payment method
        - Confirmation email sent upon completion
        - Account access may be adjusted accordingly
        
        ### Required Information
        When requesting a refund, please provide:
        - Account email address
        - Subscription details (plan type, billing date)
        - Reason for refund request
        - Any supporting documentation
        - Preferred resolution (if applicable)
        
        ## Partial Refunds and Credits
        
        ### Prorated Refunds
        In exceptional circumstances, we may offer prorated refunds for:
        - Extended service outages
        - Significant feature downgrades
        - Billing cycle adjustments
        
        ### Service Credits
        Alternative to monetary refunds:
        - Extended subscription periods
        - Additional premium features
        - Account credits for future use
        - Upgraded service tiers
        
        ## Payment Method Considerations
        
        ### Credit/Debit Cards
        - Refunds appear as credits on your statement
        - Processing time: 5-10 business days
        - May show as temporary hold before credit
        
        ### Digital Wallets (PayPal, Apple Pay, Google Pay)
        - Refunds processed through original wallet
        - Processing time: 3-5 business days
        - Notification sent by wallet provider
        
        ### Bank Transfers
        - Direct deposit to original account
        - Processing time: 7-14 business days
        - International transfers may take longer
        
        ## Dispute Resolution
        
        ### Internal Resolution
        If you disagree with a refund decision:
        - Request escalation to senior support
        - Provide additional context or evidence
        - We'll review the case within 3 business days
        - Final decision communicated in writing
        
        ### Third-Party Mediation
        For unresolved disputes:
        - Independent mediation services available
        - Shared cost arrangement
        - Binding mediation if both parties agree
        
        ### Legal Protections
        Your consumer rights under applicable law remain unaffected by this policy.
        
        ## Chargebacks and Payment Disputes
        
        ### Before Filing a Chargeback
        - Contact our support team first
        - Allow time for our refund process
        - Chargebacks may delay resolution
        - May affect future service access
        
        ### Chargeback Process
        If you file a chargeback:
        - We'll respond with transaction documentation
        - Account access may be suspended pending resolution
        - Successful chargebacks result in account closure
        - No future service access until dispute resolved
        
        ## Special Circumstances
        
        ### Subscription Upgrades/Downgrades
        - Upgrades: Prorated charge for difference
        - Downgrades: Credit applied to next billing cycle
        - Changes effective immediately
        - No refunds for downgrade differences
        
        ### Promotional Pricing
        - Refunds based on amount actually paid
        - Promotional terms may affect refund eligibility
        - Special offers may have different refund rules
        - Clearly stated in promotional terms
        
        ### Gift Subscriptions
        - Same refund rules apply to gift recipients
        - Refunds issued to original purchaser
        - Gift period must not have expired
        - Both parties notified of refund processing
        
        ## Policy Updates
        
        Changes to this Refund Policy:
        - Effective date clearly stated
        - Applies to subscriptions purchased after change date
        - Existing subscriptions retain original refund terms
        - Notification provided 30 days before changes
        
        ## Contact Information
        
        For refund requests or questions:
        
        **Primary Support**: {self.company_email}
        **Billing Department**: billing@dubaiaiagent.com
        **Address**: {self.company_address}
        **Phone**: Available through your account dashboard
        
        **Business Hours**: Sunday-Thursday, 9 AM - 6 PM GST
        **Response Time**: Within 2 business days
        
        ## Legal Considerations
        
        ### Consumer Rights
        This policy doesn't limit your rights under:
        - Consumer protection laws
        - Credit card company protections
        - Local refund regulations
        - Distance selling regulations
        
        ### Governing Law
        Refund disputes governed by UAE consumer protection laws and international payment processing regulations.
        
        ---
        
        *This Refund Policy ensures fair treatment for all {self.company_name} customers. For specific situations not covered here, contact our support team for individual assessment.*
        """)
    
    def show_legal_menu(self):
        """Display legal page navigation menu."""
        st.title("⚖️ Legal Information")
        
        st.markdown("""
        Welcome to our legal information center. Here you can find all the important legal documents and policies that govern your use of Dubai AI Agent services.
        """)
        
        # Create columns for legal page links
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            ### 📋 **Policies & Terms**
            
            **[Privacy Policy](#privacy-policy)**  
            How we collect, use, and protect your personal data
            
            **[Terms of Service](#terms-of-service)**  
            Rules and conditions for using our service
            """)
        
        with col2:
            st.markdown("""
            ### 🍪 **Data & Cookies**
            
            **[Cookie Policy](#cookie-policy)**  
            Information about cookies and tracking technologies
            
            **[Refund Policy](#refund-policy)**  
            Terms and conditions for subscription refunds
            """)
        
        st.markdown("---")
        
        # Page selection
        legal_page = st.selectbox(
            "Select a legal document to view:",
            ["Choose a document...", "Privacy Policy", "Terms of Service", "Cookie Policy", "Refund Policy"],
            key="legal_page_selector"
        )
        
        if legal_page == "Privacy Policy":
            self.show_privacy_policy()
        elif legal_page == "Terms of Service":
            self.show_terms_of_service()
        elif legal_page == "Cookie Policy":
            self.show_cookie_policy()
        elif legal_page == "Refund Policy":
            self.show_refund_policy()
        
        # Footer information
        st.markdown("---")
        st.markdown(f"""
        ### 📞 Contact Information
        
        For legal questions or concerns, contact us at:
        - **Email**: {self.company_email}
        - **Privacy Officer**: privacy@dubaiaiagent.com
        - **Address**: {self.company_address}
        
        *All legal documents were last updated on {self.last_updated}*
        """)


# Convenience functions for easy integration
def get_legal_pages():
    """Get LegalPages instance for use in other modules."""
    return LegalPages()


def show_privacy_policy():
    """Show privacy policy page."""
    legal_pages = LegalPages()
    legal_pages.show_privacy_policy()


def show_terms_of_service():
    """Show terms of service page."""
    legal_pages = LegalPages()
    legal_pages.show_terms_of_service()


def show_cookie_policy():
    """Show cookie policy page."""
    legal_pages = LegalPages()
    legal_pages.show_cookie_policy()


def show_refund_policy():
    """Show refund policy page."""
    legal_pages = LegalPages()
    legal_pages.show_refund_policy()


def show_legal_menu():
    """Show legal page menu."""
    legal_pages = LegalPages()
    legal_pages.show_legal_menu()
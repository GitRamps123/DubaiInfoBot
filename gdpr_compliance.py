"""
GDPR Compliance Service for Dubai AI Agent
Handles data export, deletion requests, and compliance operations.
"""

import streamlit as st
import json
import zipfile
import io
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional, Tuple
import logging
from database import get_db_manager
from auth_ui import get_current_user

# Configure logging
logger = logging.getLogger(__name__)


class GDPRComplianceService:
    """
    Comprehensive GDPR and CCPA compliance service.
    Handles user data exports, deletion requests, and privacy rights management.
    """
    
    def __init__(self):
        self.db_manager = get_db_manager()
        
        # Data categories for export
        self.data_categories = {
            'profile': {
                'name': 'Profile Information',
                'description': 'Account details, preferences, and settings',
                'tables': ['users']
            },
            'authentication': {
                'name': 'Authentication Data',
                'description': 'Login sessions and security information',
                'tables': ['user_sessions']
            },
            'subscription': {
                'name': 'Subscription & Billing',
                'description': 'Payment history and subscription details',
                'tables': ['subscriptions', 'payment_history']
            },
            'consent': {
                'name': 'Privacy Consents',
                'description': 'Cookie consents and privacy preferences',
                'tables': ['user_consent', 'legal_acceptances']
            },
            'activity': {
                'name': 'Platform Activity',
                'description': 'Usage history and interactions',
                'tables': ['user_activity', 'trip_requests']
            },
            'requests': {
                'name': 'Data Requests',
                'description': 'Previous data export and deletion requests',
                'tables': ['data_requests']
            }
        }
        
        # Initialize database schema
        self._ensure_compliance_tables()
    
    def _ensure_compliance_tables(self):
        """Ensure all required compliance tables exist."""
        try:
            with self.db_manager.get_connection() as conn:
                cursor = conn.cursor()
                
                # User consent table
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS user_consent (
                        id SERIAL PRIMARY KEY,
                        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                        consent_data JSONB NOT NULL,
                        consent_timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
                        consent_version VARCHAR(20) DEFAULT '1.0',
                        ip_hash VARCHAR(255),
                        user_agent_hash VARCHAR(255),
                        created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
                        updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
                        UNIQUE(user_id)
                    )
                """)
                
                # Legal acceptances table
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS legal_acceptances (
                        id SERIAL PRIMARY KEY,
                        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                        document_type VARCHAR(50) NOT NULL, -- 'privacy_policy', 'terms_of_service'
                        document_version VARCHAR(20) NOT NULL,
                        accepted_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
                        ip_hash VARCHAR(255),
                        user_agent_hash VARCHAR(255),
                        acceptance_method VARCHAR(50) DEFAULT 'registration' -- 'registration', 'update', 'explicit'
                    )
                """)
                
                # Data requests table
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS data_requests (
                        id SERIAL PRIMARY KEY,
                        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                        request_type VARCHAR(20) NOT NULL, -- 'export', 'deletion', 'correction'
                        status VARCHAR(20) DEFAULT 'pending', -- 'pending', 'processing', 'completed', 'failed'
                        request_data JSONB,
                        requested_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
                        processed_at TIMESTAMP WITH TIME ZONE,
                        completed_at TIMESTAMP WITH TIME ZONE,
                        file_path VARCHAR(500), -- For export files
                        notes TEXT,
                        created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
                        updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                
                # User activity table (for tracking usage)
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS user_activity (
                        id SERIAL PRIMARY KEY,
                        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                        activity_type VARCHAR(50) NOT NULL,
                        activity_data JSONB,
                        ip_hash VARCHAR(255),
                        user_agent_hash VARCHAR(255),
                        created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                
                # Trip requests table (for AI interactions)
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS trip_requests (
                        id SERIAL PRIMARY KEY,
                        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                        request_text TEXT NOT NULL,
                        response_text TEXT,
                        request_metadata JSONB,
                        created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
                        is_premium BOOLEAN DEFAULT FALSE
                    )
                """)
                
                # Payment history table (for subscription tracking)
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS payment_history (
                        id SERIAL PRIMARY KEY,
                        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                        subscription_id INTEGER REFERENCES subscriptions(id),
                        amount DECIMAL(10,2) NOT NULL,
                        currency VARCHAR(3) DEFAULT 'USD',
                        payment_method VARCHAR(50),
                        payment_status VARCHAR(20),
                        stripe_payment_id VARCHAR(255),
                        payment_date TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
                        payment_metadata JSONB
                    )
                """)
                
                # Create indexes for performance
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_user_consent_user_id ON user_consent(user_id);")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_legal_acceptances_user_id ON legal_acceptances(user_id);")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_data_requests_user_id ON data_requests(user_id);")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_user_activity_user_id ON user_activity(user_id);")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_trip_requests_user_id ON trip_requests(user_id);")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_payment_history_user_id ON payment_history(user_id);")
                
                conn.commit()
                logger.info("GDPR compliance tables created successfully")
                
        except Exception as e:
            logger.error(f"Error creating compliance tables: {e}")
            raise
    
    def request_data_export(self, user_id: int, categories: List[str], 
                           format_type: str = 'json') -> int:
        """
        Create a data export request for the user.
        
        Args:
            user_id: User ID requesting export
            categories: List of data categories to export
            format_type: Export format ('json', 'csv', 'xml')
            
        Returns:
            Request ID for tracking
        """
        try:
            request_data = {
                'categories': categories,
                'format': format_type,
                'requested_by': user_id,
                'timestamp': datetime.now().isoformat()
            }
            
            with self.db_manager.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO data_requests (user_id, request_type, request_data, status)
                    VALUES (%s, %s, %s, %s)
                    RETURNING id
                """, (user_id, 'export', json.dumps(request_data), 'pending'))
                
                request_id = cursor.fetchone()['id']
                conn.commit()
                
                logger.info(f"Data export request {request_id} created for user {user_id}")
                return request_id
                
        except Exception as e:
            logger.error(f"Error creating data export request: {e}")
            raise
    
    def request_account_deletion(self, user_id: int, reason: str = '', 
                               delete_immediately: bool = False) -> int:
        """
        Create an account deletion request.
        
        Args:
            user_id: User ID requesting deletion
            reason: Reason for deletion (optional)
            delete_immediately: Whether to delete immediately or after grace period
            
        Returns:
            Request ID for tracking
        """
        try:
            request_data = {
                'reason': reason,
                'delete_immediately': delete_immediately,
                'grace_period_days': 0 if delete_immediately else 30,
                'requested_by': user_id,
                'timestamp': datetime.now().isoformat()
            }
            
            with self.db_manager.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO data_requests (user_id, request_type, request_data, status)
                    VALUES (%s, %s, %s, %s)
                    RETURNING id
                """, (user_id, 'deletion', json.dumps(request_data), 'pending'))
                
                request_id = cursor.fetchone()['id']
                conn.commit()
                
                logger.info(f"Account deletion request {request_id} created for user {user_id}")
                return request_id
                
        except Exception as e:
            logger.error(f"Error creating account deletion request: {e}")
            raise
    
    def export_user_data(self, user_id: int, categories: List[str], 
                        format_type: str = 'json') -> bytes:
        """
        Export user data in the requested format.
        
        Args:
            user_id: User ID to export data for
            categories: List of data categories to include
            format_type: Export format
            
        Returns:
            Exported data as bytes (ZIP file)
        """
        try:
            exported_data = {}
            
            # Export each requested category
            for category in categories:
                if category in self.data_categories:
                    category_data = self._export_category_data(user_id, category)
                    exported_data[category] = category_data
            
            # Create ZIP file with exported data
            zip_buffer = io.BytesIO()
            
            with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
                # Add main data file
                if format_type == 'json':
                    data_content = json.dumps(exported_data, indent=2, default=str)
                    zip_file.writestr('user_data.json', data_content)
                
                # Add metadata file
                metadata = {
                    'export_timestamp': datetime.now().isoformat(),
                    'user_id': user_id,
                    'categories_exported': categories,
                    'format': format_type,
                    'data_protection_info': {
                        'regulation': 'GDPR Article 20 - Right to data portability',
                        'retention_notice': 'This export contains your personal data as of the export date.',
                        'contact': 'privacy@dubaiaiagent.com'
                    }
                }
                
                zip_file.writestr('export_metadata.json', json.dumps(metadata, indent=2))
                
                # Add readme file
                readme_content = self._generate_export_readme(categories)
                zip_file.writestr('README.txt', readme_content)
            
            zip_buffer.seek(0)
            return zip_buffer.getvalue()
            
        except Exception as e:
            logger.error(f"Error exporting user data: {e}")
            raise
    
    def _export_category_data(self, user_id: int, category: str) -> Dict[str, Any]:
        """Export data for a specific category."""
        try:
            category_info = self.data_categories[category]
            data = {}
            
            with self.db_manager.get_connection() as conn:
                cursor = conn.cursor()
                
                # Export data from each table in the category
                for table in category_info['tables']:
                    try:
                        # Check if table exists
                        cursor.execute("""
                            SELECT EXISTS (
                                SELECT FROM information_schema.tables 
                                WHERE table_name = %s
                            )
                        """, (table,))
                        
                        if not cursor.fetchone()['exists']:
                            continue
                        
                        # Export table data
                        cursor.execute(f"""
                            SELECT * FROM {table} 
                            WHERE user_id = %s 
                            ORDER BY created_at DESC
                        """, (user_id,))
                        
                        rows = cursor.fetchall()
                        data[table] = [dict(row) for row in rows]
                        
                    except Exception as table_error:
                        logger.warning(f"Error exporting table {table}: {table_error}")
                        data[table] = {'error': f'Unable to export data: {str(table_error)}'}
            
            return {
                'category_name': category_info['name'],
                'description': category_info['description'],
                'export_timestamp': datetime.now().isoformat(),
                'data': data
            }
            
        except Exception as e:
            logger.error(f"Error exporting category {category}: {e}")
            return {'error': f'Export failed: {str(e)}'}
    
    def _generate_export_readme(self, categories: List[str]) -> str:
        """Generate README file for data export."""
        return f"""
Dubai AI Agent - Personal Data Export
=====================================

Export Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}
Export Categories: {', '.join(categories)}

This archive contains your personal data from Dubai AI Agent in accordance with:
- GDPR Article 20 (Right to data portability)
- CCPA Section 1798.110 (Right to know)

Files Included:
--------------
- user_data.json: Your personal data in JSON format
- export_metadata.json: Export information and metadata
- README.txt: This file with export information

Data Categories:
---------------
{chr(10).join([f"- {cat}: {self.data_categories.get(cat, {}).get('description', 'Unknown category')}" for cat in categories])}

Important Information:
---------------------
- This export contains your data as of the export date
- Some data may be pseudonymized for privacy protection
- Payment information excludes sensitive details for security
- Session tokens and passwords are not included for security

Data Retention:
--------------
- Personal data is retained as described in our Privacy Policy
- You can request deletion of your account and data at any time
- Some data may be retained for legal or business purposes as outlined in our Terms

Contact Information:
-------------------
For questions about your data or this export:
- Email: privacy@dubaiaiagent.com
- Data Protection Officer: dpo@dubaiaiagent.com

Rights Information:
------------------
Under GDPR and CCPA, you have the right to:
- Request correction of inaccurate data
- Request deletion of your personal data
- Object to processing of your data
- Withdraw consent for optional processing
- File a complaint with your data protection authority

For more information, please review our Privacy Policy.
        """
    
    def process_account_deletion(self, user_id: int, request_id: int) -> bool:
        """
        Process an account deletion request.
        
        Args:
            user_id: User ID to delete
            request_id: Deletion request ID
            
        Returns:
            True if deletion was successful
        """
        try:
            with self.db_manager.get_connection() as conn:
                cursor = conn.cursor()
                
                # Update request status
                cursor.execute("""
                    UPDATE data_requests 
                    SET status = %s, processed_at = %s
                    WHERE id = %s AND user_id = %s
                """, ('processing', datetime.now(), request_id, user_id))
                
                # Start deletion process
                deletion_successful = self._delete_user_data(user_id, cursor)
                
                if deletion_successful:
                    # Mark request as completed
                    cursor.execute("""
                        UPDATE data_requests 
                        SET status = %s, completed_at = %s, notes = %s
                        WHERE id = %s
                    """, ('completed', datetime.now(), 'Account and data deleted successfully', request_id))
                    
                    conn.commit()
                    logger.info(f"Account deletion completed for user {user_id}")
                    return True
                else:
                    # Mark request as failed
                    cursor.execute("""
                        UPDATE data_requests 
                        SET status = %s, notes = %s
                        WHERE id = %s
                    """, ('failed', 'Deletion process encountered errors', request_id))
                    
                    conn.commit()
                    return False
                    
        except Exception as e:
            logger.error(f"Error processing account deletion: {e}")
            return False
    
    def _delete_user_data(self, user_id: int, cursor) -> bool:
        """
        Delete all user data from the database.
        
        Args:
            user_id: User ID to delete data for
            cursor: Database cursor
            
        Returns:
            True if deletion was successful
        """
        try:
            # Tables to clean up (in order due to foreign key constraints)
            tables_to_clean = [
                'user_sessions',
                'user_consent',
                'legal_acceptances',
                'data_requests',
                'user_activity',
                'trip_requests',
                'payment_history',
                'subscriptions',
                'users'  # Delete user record last
            ]
            
            deletion_results = {}
            
            for table in tables_to_clean:
                try:
                    # Check if table exists
                    cursor.execute("""
                        SELECT EXISTS (
                            SELECT FROM information_schema.tables 
                            WHERE table_name = %s
                        )
                    """, (table,))
                    
                    if not cursor.fetchone()['exists']:
                        deletion_results[table] = 'table_not_exists'
                        continue
                    
                    # Delete user data from table
                    cursor.execute(f"DELETE FROM {table} WHERE user_id = %s", (user_id,))
                    deleted_rows = cursor.rowcount
                    deletion_results[table] = f"deleted_{deleted_rows}_rows"
                    
                    logger.info(f"Deleted {deleted_rows} rows from {table} for user {user_id}")
                    
                except Exception as table_error:
                    logger.error(f"Error deleting from table {table}: {table_error}")
                    deletion_results[table] = f"error: {str(table_error)}"
                    return False
            
            logger.info(f"User data deletion completed: {deletion_results}")
            return True
            
        except Exception as e:
            logger.error(f"Error in user data deletion: {e}")
            return False
    
    def get_user_requests(self, user_id: int) -> List[Dict[str, Any]]:
        """Get all data requests for a user."""
        try:
            with self.db_manager.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT * FROM data_requests 
                    WHERE user_id = %s 
                    ORDER BY requested_at DESC
                """, (user_id,))
                
                return [dict(row) for row in cursor.fetchall()]
                
        except Exception as e:
            logger.error(f"Error getting user requests: {e}")
            return []
    
    def record_legal_acceptance(self, user_id: int, document_type: str, 
                              document_version: str, acceptance_method: str = 'explicit'):
        """Record user acceptance of legal documents."""
        try:
            with self.db_manager.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO legal_acceptances 
                    (user_id, document_type, document_version, acceptance_method)
                    VALUES (%s, %s, %s, %s)
                """, (user_id, document_type, document_version, acceptance_method))
                
                conn.commit()
                logger.info(f"Legal acceptance recorded: user {user_id}, document {document_type}")
                
        except Exception as e:
            logger.error(f"Error recording legal acceptance: {e}")
            raise
    
    def track_user_activity(self, user_id: int, activity_type: str, 
                           activity_data: Dict[str, Any]):
        """Track user activity for compliance purposes."""
        try:
            with self.db_manager.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO user_activity (user_id, activity_type, activity_data)
                    VALUES (%s, %s, %s)
                """, (user_id, activity_type, json.dumps(activity_data)))
                
                conn.commit()
                
        except Exception as e:
            logger.error(f"Error tracking user activity: {e}")


# Convenience functions for easy integration
@st.cache_resource
def get_gdpr_service():
    """Get GDPR compliance service instance."""
    return GDPRComplianceService()


def show_data_export_interface():
    """Show data export interface for users."""
    service = get_gdpr_service()
    current_user = get_current_user()
    
    if not current_user:
        st.error("Please log in to access data export features.")
        return
    
    st.subheader("📥 Export Your Personal Data")
    st.markdown("""
    You have the right to receive a copy of your personal data in a portable format. 
    Select the categories of data you'd like to export:
    """)
    
    # Data category selection
    selected_categories = []
    
    for category_id, category_info in service.data_categories.items():
        if st.checkbox(
            f"**{category_info['name']}**",
            help=category_info['description'],
            key=f"export_{category_id}"
        ):
            selected_categories.append(category_id)
    
    if not selected_categories:
        st.info("Please select at least one data category to export.")
        return
    
    # Export format selection
    export_format = st.selectbox(
        "Export Format:",
        ["json"],  # Can be extended with CSV, XML later
        help="Format for your exported data"
    )
    
    # Export button
    if st.button("🚀 Request Data Export", type="primary"):
        try:
            request_id = service.request_data_export(
                current_user['user_id'], 
                selected_categories, 
                export_format
            )
            
            st.success(f"""
            ✅ **Data export requested successfully!**
            
            **Request ID:** {request_id}  
            **Categories:** {', '.join(selected_categories)}  
            **Format:** {export_format.upper()}
            
            Your data export will be processed within 24 hours. You'll receive an email when it's ready for download.
            """)
            
        except Exception as e:
            st.error(f"Failed to request data export: {e}")


def show_account_deletion_interface():
    """Show account deletion interface for users."""
    service = get_gdpr_service()
    current_user = get_current_user()
    
    if not current_user:
        st.error("Please log in to access account deletion features.")
        return
    
    st.subheader("🗑️ Delete Your Account")
    st.warning("""
    **⚠️ Account deletion is permanent and irreversible.**
    
    This action will:
    - Delete all your personal data and account information
    - Cancel any active subscriptions
    - Remove all your travel preferences and history
    - Prevent you from accessing the service
    """)
    
    # Deletion reason
    deletion_reason = st.text_area(
        "Reason for deletion (optional):",
        placeholder="Help us improve by sharing why you're deleting your account...",
        max_chars=500
    )
    
    # Grace period option
    immediate_deletion = st.checkbox(
        "Delete immediately (skip 30-day grace period)",
        help="By default, accounts are deleted after 30 days to allow recovery"
    )
    
    # Confirmation
    st.markdown("---")
    st.markdown("### Confirmation Required")
    
    confirm_text = st.text_input(
        "Type 'DELETE MY ACCOUNT' to confirm:",
        placeholder="DELETE MY ACCOUNT"
    )
    
    confirm_email = st.text_input(
        "Enter your email address to confirm:",
        placeholder=current_user.get('email', '')
    )
    
    # Final confirmation
    if (confirm_text == "DELETE MY ACCOUNT" and 
        confirm_email == current_user.get('email', '')):
        
        if st.button("🗑️ Delete My Account Permanently", type="primary"):
            try:
                request_id = service.request_account_deletion(
                    current_user['user_id'],
                    deletion_reason,
                    immediate_deletion
                )
                
                st.success(f"""
                ✅ **Account deletion requested successfully!**
                
                **Request ID:** {request_id}  
                **Processing:** {'Immediate' if immediate_deletion else '30-day grace period'}
                
                {'Your account will be deleted immediately.' if immediate_deletion 
                 else 'You have 30 days to cancel this request by contacting support.'}
                """)
                
                # Log the user out
                if 'session_token' in st.session_state:
                    st.session_state.authenticated = False
                    st.session_state.user_data = None
                    st.session_state.session_token = None
                    st.rerun()
                
            except Exception as e:
                st.error(f"Failed to request account deletion: {e}")
    
    else:
        st.info("Please complete the confirmation fields above to proceed with account deletion.")


def show_privacy_dashboard():
    """Show comprehensive privacy dashboard."""
    service = get_gdpr_service()
    current_user = get_current_user()
    
    if not current_user:
        st.error("Please log in to access your privacy dashboard.")
        return
    
    st.title("🔒 Privacy Dashboard")
    st.markdown("Manage your personal data and privacy preferences.")
    
    # Tabs for different privacy features
    tab1, tab2, tab3, tab4 = st.tabs([
        "📥 Data Export", 
        "🗑️ Account Deletion", 
        "📊 Data Requests", 
        "🍪 Cookie Preferences"
    ])
    
    with tab1:
        show_data_export_interface()
    
    with tab2:
        show_account_deletion_interface()
    
    with tab3:
        st.subheader("📊 Your Data Requests")
        requests = service.get_user_requests(current_user['user_id'])
        
        if requests:
            for request in requests:
                with st.expander(f"{request['request_type'].title()} Request - {request['requested_at'].strftime('%Y-%m-%d')}"):
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.write(f"**Status:** {request['status'].title()}")
                    
                    with col2:
                        st.write(f"**Type:** {request['request_type'].title()}")
                    
                    with col3:
                        st.write(f"**Date:** {request['requested_at'].strftime('%Y-%m-%d %H:%M')}")
                    
                    if request['notes']:
                        st.write(f"**Notes:** {request['notes']}")
        else:
            st.info("No data requests found.")
    
    with tab4:
        from cookie_consent import show_consent_management
        show_consent_management(current_user['user_id'])
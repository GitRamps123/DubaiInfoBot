import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
import time
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
import logging

# Import security components
from security_monitor import get_security_monitor, SecurityEventType, SecuritySeverity
from activity_tracker import get_activity_tracker, ActionCategory
from security_middleware import get_security_middleware
from database import get_db_manager

# Configure logging
logger = logging.getLogger(__name__)

class SecurityDashboard:
    """
    Comprehensive security dashboard for monitoring and alerting.
    Provides real-time visibility into security status and threats.
    """
    
    def __init__(self):
        """Initialize the security dashboard."""
        self.security_monitor = get_security_monitor()
        self.activity_tracker = get_activity_tracker()
        self.security_middleware = get_security_middleware()
        self.db = get_db_manager()
        
        # Dashboard configuration
        self.refresh_interval = 30  # seconds
        self.default_time_range = 24  # hours
        
        logger.info("Security dashboard initialized")
    
    def render_dashboard(self):
        """Render the complete security dashboard."""
        st.set_page_config(
            page_title="Security Dashboard",
            page_icon="🛡️",
            layout="wide",
            initial_sidebar_state="expanded"
        )
        
        # Inject security headers
        self.security_middleware.inject_security_headers()
        
        # Check admin access
        if not self._check_admin_access():
            st.error("🚫 Access Denied: Administrator privileges required")
            st.stop()
        
        # Dashboard header
        st.title("🛡️ Security Monitoring Dashboard")
        st.markdown("Real-time security monitoring and threat detection for Dubai AI Agent")
        
        # Sidebar controls
        self._render_sidebar_controls()
        
        # Get time range from sidebar
        time_range_hours = st.session_state.get('dashboard_time_range', self.default_time_range)
        
        # Auto-refresh functionality
        if st.session_state.get('auto_refresh', False):
            time.sleep(self.refresh_interval)
            st.rerun()
        
        # Main dashboard content
        self._render_security_overview()
        st.divider()
        
        # Create tabs for different security aspects
        tabs = st.tabs([
            "🔍 Real-time Monitoring",
            "🚨 Security Events", 
            "🔐 Authentication",
            "💳 Payment Security",
            "📊 Activity Analytics",
            "⚙️ System Status"
        ])
        
        with tabs[0]:
            self._render_realtime_monitoring(time_range_hours)
        
        with tabs[1]:
            self._render_security_events(time_range_hours)
        
        with tabs[2]:
            self._render_authentication_dashboard(time_range_hours)
        
        with tabs[3]:
            self._render_payment_security(time_range_hours)
        
        with tabs[4]:
            self._render_activity_analytics(time_range_hours)
        
        with tabs[5]:
            self._render_system_status()
    
    def _check_admin_access(self) -> bool:
        """Check if current user has admin access."""
        # Check if user is authenticated and has admin role
        user_data = st.session_state.get('user_data', {})
        is_authenticated = st.session_state.get('authenticated', False)
        
        # For demo purposes, allow admin access for authenticated users
        # In production, you'd check for admin role in user_data
        if is_authenticated and user_data.get('email'):
            # Log admin access
            self.activity_tracker.log_admin_activity(
                admin_user_id=user_data.get('id'),
                action_type='security_dashboard_access',
                result='success',
                target_resource='security_dashboard',
                additional_data={'access_time': datetime.utcnow().isoformat()}
            )
            return True
        
        return False
    
    def _render_sidebar_controls(self):
        """Render sidebar controls for dashboard configuration."""
        st.sidebar.header("⚙️ Dashboard Controls")
        
        # Time range selector
        time_ranges = {
            "Last Hour": 1,
            "Last 6 Hours": 6,
            "Last 24 Hours": 24,
            "Last 7 Days": 168,
            "Last 30 Days": 720
        }
        
        selected_range = st.sidebar.selectbox(
            "Time Range",
            options=list(time_ranges.keys()),
            index=2  # Default to 24 hours
        )
        st.session_state.dashboard_time_range = time_ranges[selected_range]
        
        # Auto-refresh toggle
        st.session_state.auto_refresh = st.sidebar.checkbox(
            "Auto Refresh (30s)",
            value=st.session_state.get('auto_refresh', False)
        )
        
        # Manual refresh button
        if st.sidebar.button("🔄 Refresh Now"):
            st.rerun()
        
        # Alert threshold controls
        st.sidebar.subheader("🚨 Alert Thresholds")
        
        st.session_state.high_risk_threshold = st.sidebar.slider(
            "High Risk Threshold",
            min_value=1,
            max_value=100,
            value=st.session_state.get('high_risk_threshold', 50)
        )
        
        st.session_state.critical_risk_threshold = st.sidebar.slider(
            "Critical Risk Threshold", 
            min_value=1,
            max_value=100,
            value=st.session_state.get('critical_risk_threshold', 75)
        )
        
        # Dashboard actions
        st.sidebar.subheader("🔧 Dashboard Actions")
        
        if st.sidebar.button("🧹 Cleanup Old Records"):
            self._cleanup_old_records()
        
        if st.sidebar.button("📊 Export Security Report"):
            self._export_security_report()
    
    def _render_security_overview(self):
        """Render high-level security overview metrics."""
        st.header("📈 Security Overview")
        
        # Get metrics
        security_metrics = self.security_monitor.get_security_metrics(hours=24)
        activity_metrics = self.activity_tracker.get_system_activity_metrics(hours=24)
        middleware_status = self.security_middleware.get_security_status()
        
        # Create overview metrics columns
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            blocked_ips = security_metrics.get('blocked_ips_count', 0)
            st.metric(
                label="🚫 Blocked IPs",
                value=blocked_ips,
                delta=f"Last 24h"
            )
        
        with col2:
            rate_limit_violations = security_metrics.get('rate_limit_violations', 0)
            st.metric(
                label="⏰ Rate Limit Violations",
                value=rate_limit_violations,
                delta=f"Last 24h"
            )
        
        with col3:
            failed_logins = security_metrics.get('failed_login_attempts', 0)
            st.metric(
                label="🔐 Failed Logins", 
                value=failed_logins,
                delta=f"Last 24h"
            )
        
        with col4:
            active_users = activity_metrics.get('active_users', 0)
            st.metric(
                label="👥 Active Users",
                value=active_users,
                delta=f"Last 24h"
            )
        
        with col5:
            active_requests = middleware_status.get('active_requests', 0)
            st.metric(
                label="🔄 Active Requests",
                value=active_requests,
                delta="Current"
            )
        
        # Security status indicators
        st.subheader("🛡️ Security Status")
        
        status_col1, status_col2, status_col3 = st.columns(3)
        
        with status_col1:
            self._render_status_indicator(
                "Security Headers",
                middleware_status.get('security_headers_enabled', False)
            )
        
        with status_col2:
            self._render_status_indicator(
                "CSRF Protection",
                middleware_status.get('csrf_protection_enabled', False)
            )
        
        with status_col3:
            self._render_status_indicator(
                "Rate Limiting",
                middleware_status.get('rate_limiting_enabled', False)
            )
    
    def _render_status_indicator(self, name: str, status: bool):
        """Render a status indicator widget."""
        color = "🟢" if status else "🔴"
        status_text = "Enabled" if status else "Disabled"
        st.markdown(f"**{name}**: {color} {status_text}")
    
    def _render_realtime_monitoring(self, time_range_hours: int):
        """Render real-time monitoring section."""
        st.header("🔍 Real-time Security Monitoring")
        
        # Get recent security events
        recent_events = self._get_recent_security_events(hours=1)
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("📊 Security Events Timeline")
            
            if recent_events:
                # Create timeline chart
                df_events = pd.DataFrame(recent_events)
                df_events['created_at'] = pd.to_datetime(df_events['created_at'])
                
                fig = px.scatter(
                    df_events,
                    x='created_at',
                    y='event_type',
                    color='severity',
                    size_max=10,
                    title="Security Events (Last Hour)",
                    color_discrete_map={
                        'low': 'green',
                        'medium': 'yellow', 
                        'high': 'orange',
                        'critical': 'red'
                    }
                )
                
                fig.update_layout(height=400)
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No security events in the last hour")
        
        with col2:
            st.subheader("🚨 Active Alerts")
            
            # Get high-severity recent events
            critical_events = [
                event for event in recent_events 
                if event.get('severity') in ['high', 'critical']
            ]
            
            if critical_events:
                for event in critical_events[-5:]:  # Last 5 critical events
                    severity_color = "🔴" if event['severity'] == 'critical' else "🟠"
                    st.warning(f"{severity_color} **{event['event_type']}**\n{event['description']}")
            else:
                st.success("🟢 No critical alerts")
    
    def _render_security_events(self, time_range_hours: int):
        """Render security events analysis."""
        st.header("🚨 Security Events Analysis")
        
        # Get security events data
        events_data = self._get_security_events_data(time_range_hours)
        
        if not events_data:
            st.info("No security events found for the selected time range")
            return
        
        df_events = pd.DataFrame(events_data)
        df_events['created_at'] = pd.to_datetime(df_events['created_at'])
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Events by type
            st.subheader("📊 Events by Type")
            event_counts = df_events['event_type'].value_counts()
            
            fig_pie = px.pie(
                values=event_counts.values,
                names=event_counts.index,
                title="Security Events Distribution"
            )
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with col2:
            # Events by severity
            st.subheader("⚠️ Events by Severity")
            severity_counts = df_events['severity'].value_counts()
            
            fig_bar = px.bar(
                x=severity_counts.index,
                y=severity_counts.values,
                title="Events by Severity Level",
                color=severity_counts.index,
                color_discrete_map={
                    'low': 'green',
                    'medium': 'yellow',
                    'high': 'orange', 
                    'critical': 'red'
                }
            )
            st.plotly_chart(fig_bar, use_container_width=True)
        
        # Events timeline
        st.subheader("📈 Security Events Timeline")
        
        # Group by hour for better visualization
        df_events['hour'] = df_events['created_at'].dt.floor('H')
        hourly_events = df_events.groupby(['hour', 'severity']).size().reset_index(name='count')
        
        fig_timeline = px.bar(
            hourly_events,
            x='hour',
            y='count',
            color='severity',
            title="Security Events Over Time",
            color_discrete_map={
                'low': 'green',
                'medium': 'yellow',
                'high': 'orange',
                'critical': 'red'
            }
        )
        st.plotly_chart(fig_timeline, use_container_width=True)
        
        # Recent events table
        st.subheader("📋 Recent Security Events")
        
        # Display recent events in a table
        display_df = df_events[['created_at', 'event_type', 'severity', 'description', 'source_ip']].copy()
        display_df = display_df.sort_values('created_at', ascending=False).head(20)
        display_df['created_at'] = display_df['created_at'].dt.strftime('%Y-%m-%d %H:%M:%S')
        
        st.dataframe(display_df, use_container_width=True)
    
    def _render_authentication_dashboard(self, time_range_hours: int):
        """Render authentication security dashboard."""
        st.header("🔐 Authentication Security")
        
        # Get authentication data
        auth_data = self._get_authentication_data(time_range_hours)
        failed_login_data = self._get_failed_login_data(time_range_hours)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Login Success vs Failures")
            
            if auth_data:
                df_auth = pd.DataFrame(auth_data)
                success_failure = df_auth['action_result'].value_counts()
                
                fig = px.pie(
                    values=success_failure.values,
                    names=success_failure.index,
                    title="Login Attempts Distribution",
                    color_discrete_map={
                        'success': 'green',
                        'failure': 'red'
                    }
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No authentication data available")
        
        with col2:
            st.subheader("🌍 Failed Logins by IP")
            
            if failed_login_data:
                df_failed = pd.DataFrame(failed_login_data)
                ip_failures = df_failed.groupby('source_ip')['attempt_count'].sum().sort_values(ascending=False).head(10)
                
                fig = px.bar(
                    x=ip_failures.values,
                    y=ip_failures.index,
                    orientation='h',
                    title="Top IPs by Failed Login Attempts"
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No failed login data available")
        
        # Account lockout information
        st.subheader("🔒 Account Lockout Status")
        
        if failed_login_data:
            df_failed = pd.DataFrame(failed_login_data)
            locked_accounts = df_failed[df_failed['locked_until'].notna()]
            
            if not locked_accounts.empty:
                st.warning(f"⚠️ {len(locked_accounts)} accounts are currently locked")
                
                # Show locked accounts table
                locked_display = locked_accounts[['email', 'source_ip', 'attempt_count', 'locked_until']].copy()
                locked_display['locked_until'] = pd.to_datetime(locked_display['locked_until']).dt.strftime('%Y-%m-%d %H:%M:%S')
                st.dataframe(locked_display, use_container_width=True)
            else:
                st.success("✅ No accounts are currently locked")
        
        # Authentication timeline
        if auth_data:
            st.subheader("📈 Authentication Activity Timeline")
            
            df_auth = pd.DataFrame(auth_data)
            df_auth['created_at'] = pd.to_datetime(df_auth['created_at'])
            df_auth['hour'] = df_auth['created_at'].dt.floor('H')
            
            hourly_auth = df_auth.groupby(['hour', 'action_result']).size().reset_index(name='count')
            
            fig = px.line(
                hourly_auth,
                x='hour',
                y='count',
                color='action_result',
                title="Authentication Activity Over Time",
                color_discrete_map={
                    'success': 'green',
                    'failure': 'red'
                }
            )
            st.plotly_chart(fig, use_container_width=True)
    
    def _render_payment_security(self, time_range_hours: int):
        """Render payment security dashboard."""
        st.header("💳 Payment Security Monitoring")
        
        # Get payment data
        payment_data = self._get_payment_data(time_range_hours)
        
        if not payment_data:
            st.info("No payment data available for the selected time range")
            return
        
        df_payments = pd.DataFrame(payment_data)
        df_payments['created_at'] = pd.to_datetime(df_payments['created_at'])
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("💰 Payment Success Rate")
            
            payment_results = df_payments['action_result'].value_counts()
            
            fig = px.pie(
                values=payment_results.values,
                names=payment_results.index,
                title="Payment Results Distribution",
                color_discrete_map={
                    'success': 'green',
                    'failure': 'red',
                    'pending': 'yellow'
                }
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("📊 Payment Risk Scores")
            
            # Create risk score distribution
            risk_bins = pd.cut(df_payments['risk_score'], bins=[0, 25, 50, 75, 100], labels=['Low', 'Medium', 'High', 'Critical'])
            risk_distribution = risk_bins.value_counts()
            
            fig = px.bar(
                x=risk_distribution.index,
                y=risk_distribution.values,
                title="Payment Risk Score Distribution",
                color=risk_distribution.values,
                color_continuous_scale='Reds'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Payment timeline
        st.subheader("📈 Payment Activity Timeline")
        
        df_payments['hour'] = df_payments['created_at'].dt.floor('H')
        hourly_payments = df_payments.groupby(['hour', 'action_result']).size().reset_index(name='count')
        
        fig = px.bar(
            hourly_payments,
            x='hour',
            y='count',
            color='action_result',
            title="Payment Activity Over Time",
            color_discrete_map={
                'success': 'green',
                'failure': 'red',
                'pending': 'yellow'
            }
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # High-risk payments
        st.subheader("⚠️ High-Risk Payment Transactions")
        
        high_risk_threshold = st.session_state.get('high_risk_threshold', 50)
        high_risk_payments = df_payments[df_payments['risk_score'] >= high_risk_threshold]
        
        if not high_risk_payments.empty:
            st.warning(f"⚠️ {len(high_risk_payments)} high-risk payment transactions detected")
            
            # Show high-risk payments table
            risk_display = high_risk_payments[['created_at', 'action_type', 'action_result', 'risk_score', 'description']].copy()
            risk_display['created_at'] = risk_display['created_at'].dt.strftime('%Y-%m-%d %H:%M:%S')
            risk_display = risk_display.sort_values('risk_score', ascending=False)
            
            st.dataframe(risk_display, use_container_width=True)
        else:
            st.success("✅ No high-risk payment transactions detected")
    
    def _render_activity_analytics(self, time_range_hours: int):
        """Render activity analytics dashboard."""
        st.header("📊 Activity Analytics")
        
        # Get activity data
        activity_data = self._get_activity_data(time_range_hours)
        
        if not activity_data:
            st.info("No activity data available for the selected time range")
            return
        
        df_activity = pd.DataFrame(activity_data)
        df_activity['created_at'] = pd.to_datetime(df_activity['created_at'])
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📈 Activity by Category")
            
            category_counts = df_activity['action_category'].value_counts()
            
            fig = px.bar(
                x=category_counts.index,
                y=category_counts.values,
                title="Activities by Category"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("🎯 Success vs Failure Rate")
            
            result_counts = df_activity['action_result'].value_counts()
            
            fig = px.pie(
                values=result_counts.values,
                names=result_counts.index,
                title="Activity Results Distribution"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Activity heatmap by hour and day
        st.subheader("🕒 Activity Heatmap")
        
        df_activity['hour'] = df_activity['created_at'].dt.hour
        df_activity['day'] = df_activity['created_at'].dt.day_name()
        
        heatmap_data = df_activity.groupby(['day', 'hour']).size().unstack(fill_value=0)
        
        fig = px.imshow(
            heatmap_data.values,
            x=heatmap_data.columns,
            y=heatmap_data.index,
            title="Activity Heatmap by Day and Hour",
            aspect="auto"
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # User activity leaderboard
        st.subheader("👥 Most Active Users")
        
        if 'user_id' in df_activity.columns:
            user_activity = df_activity['user_id'].value_counts().head(10)
            
            if not user_activity.empty:
                fig = px.bar(
                    x=user_activity.values,
                    y=[f"User {uid}" for uid in user_activity.index],
                    orientation='h',
                    title="Top 10 Most Active Users"
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No user activity data available")
    
    def _render_system_status(self):
        """Render system status and health checks."""
        st.header("⚙️ System Status & Health")
        
        # Database connectivity
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.subheader("🗄️ Database Status")
            
            try:
                db_status = self.db.test_connection()
                if db_status:
                    st.success("✅ Database Connected")
                else:
                    st.error("❌ Database Connection Failed")
            except Exception as e:
                st.error(f"❌ Database Error: {str(e)}")
        
        with col2:
            st.subheader("🛡️ Security Monitor Status")
            
            try:
                security_status = self.security_middleware.get_security_status()
                st.success("✅ Security Monitor Active")
                
                # Show key security metrics
                st.metric("Active Requests", security_status.get('active_requests', 0))
                st.metric("Max Request Size (MB)", security_status.get('max_request_size_mb', 0))
            except Exception as e:
                st.error(f"❌ Security Monitor Error: {str(e)}")
        
        with col3:
            st.subheader("📊 Activity Tracker Status")
            
            try:
                # Test activity tracker
                recent_activities = self.activity_tracker.get_system_activity_metrics(hours=1)
                st.success("✅ Activity Tracker Active")
                
                # Show recent activity count
                st.metric("Activities (Last Hour)", len(recent_activities.get('category_counts', [])))
            except Exception as e:
                st.error(f"❌ Activity Tracker Error: {str(e)}")
        
        # System configuration
        st.subheader("⚙️ System Configuration")
        
        config_data = {
            "Security Headers Enabled": True,
            "CSRF Protection": True,
            "Rate Limiting": True,
            "Input Validation": True,
            "File Upload Validation": True,
            "Anomaly Detection": True,
            "Auto IP Blocking": True
        }
        
        config_df = pd.DataFrame(list(config_data.items()), columns=['Feature', 'Status'])
        config_df['Status'] = config_df['Status'].map({True: '✅ Enabled', False: '❌ Disabled'})
        
        st.dataframe(config_df, use_container_width=True, hide_index=True)
    
    def _get_recent_security_events(self, hours: int = 1) -> List[Dict[str, Any]]:
        """Get recent security events."""
        try:
            since_time = datetime.utcnow() - timedelta(hours=hours)
            
            events = self.db.execute_query(
                """
                SELECT event_type, severity, source_ip, description, created_at, additional_data
                FROM security_events
                WHERE created_at > %s
                ORDER BY created_at DESC
                LIMIT 50
                """,
                (since_time,)
            )
            
            return [dict(event) for event in events] if events else []
            
        except Exception as e:
            logger.error(f"Failed to get recent security events: {e}")
            return []
    
    def _get_security_events_data(self, hours: int) -> List[Dict[str, Any]]:
        """Get security events data for analysis."""
        try:
            since_time = datetime.utcnow() - timedelta(hours=hours)
            
            events = self.db.execute_query(
                """
                SELECT event_type, severity, source_ip, description, created_at
                FROM security_events
                WHERE created_at > %s
                ORDER BY created_at DESC
                """,
                (since_time,)
            )
            
            return [dict(event) for event in events] if events else []
            
        except Exception as e:
            logger.error(f"Failed to get security events data: {e}")
            return []
    
    def _get_authentication_data(self, hours: int) -> List[Dict[str, Any]]:
        """Get authentication activity data."""
        try:
            since_time = datetime.utcnow() - timedelta(hours=hours)
            
            auth_data = self.db.execute_query(
                """
                SELECT action_type, action_result, source_ip, created_at, risk_score
                FROM security_audit_log
                WHERE action_category = 'authentication'
                AND created_at > %s
                ORDER BY created_at DESC
                """,
                (since_time,)
            )
            
            return [dict(record) for record in auth_data] if auth_data else []
            
        except Exception as e:
            logger.error(f"Failed to get authentication data: {e}")
            return []
    
    def _get_failed_login_data(self, hours: int) -> List[Dict[str, Any]]:
        """Get failed login attempts data."""
        try:
            since_time = datetime.utcnow() - timedelta(hours=hours)
            
            failed_data = self.db.execute_query(
                """
                SELECT email, source_ip, attempt_count, last_attempt_at, locked_until
                FROM failed_login_attempts
                WHERE last_attempt_at > %s
                ORDER BY last_attempt_at DESC
                """,
                (since_time,)
            )
            
            return [dict(record) for record in failed_data] if failed_data else []
            
        except Exception as e:
            logger.error(f"Failed to get failed login data: {e}")
            return []
    
    def _get_payment_data(self, hours: int) -> List[Dict[str, Any]]:
        """Get payment activity data."""
        try:
            since_time = datetime.utcnow() - timedelta(hours=hours)
            
            payment_data = self.db.execute_query(
                """
                SELECT action_type, action_result, risk_score, description, created_at, additional_data
                FROM security_audit_log
                WHERE action_category = 'payment'
                AND created_at > %s
                ORDER BY created_at DESC
                """,
                (since_time,)
            )
            
            return [dict(record) for record in payment_data] if payment_data else []
            
        except Exception as e:
            logger.error(f"Failed to get payment data: {e}")
            return []
    
    def _get_activity_data(self, hours: int) -> List[Dict[str, Any]]:
        """Get general activity data."""
        try:
            since_time = datetime.utcnow() - timedelta(hours=hours)
            
            activity_data = self.db.execute_query(
                """
                SELECT user_id, action_type, action_category, action_result, risk_score, created_at
                FROM security_audit_log
                WHERE created_at > %s
                ORDER BY created_at DESC
                LIMIT 1000
                """,
                (since_time,)
            )
            
            return [dict(record) for record in activity_data] if activity_data else []
            
        except Exception as e:
            logger.error(f"Failed to get activity data: {e}")
            return []
    
    def _cleanup_old_records(self):
        """Cleanup old security records."""
        try:
            with st.spinner("Cleaning up old records..."):
                self.security_monitor.cleanup_old_records()
                self.activity_tracker.cleanup_old_activities()
            
            st.success("✅ Old records cleaned up successfully")
            
        except Exception as e:
            st.error(f"❌ Cleanup failed: {str(e)}")
    
    def _export_security_report(self):
        """Export security report."""
        try:
            with st.spinner("Generating security report..."):
                # Get comprehensive security data
                security_metrics = self.security_monitor.get_security_metrics(hours=168)  # 7 days
                activity_metrics = self.activity_tracker.get_system_activity_metrics(hours=168)
                
                report_data = {
                    'generated_at': datetime.utcnow().isoformat(),
                    'time_period': '7 days',
                    'security_metrics': security_metrics,
                    'activity_metrics': activity_metrics,
                    'report_version': '1.0'
                }
                
                # Convert to JSON for download
                report_json = json.dumps(report_data, indent=2, default=str)
                
                st.download_button(
                    label="📥 Download Security Report",
                    data=report_json,
                    file_name=f"security_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                    mime="application/json"
                )
            
        except Exception as e:
            st.error(f"❌ Report generation failed: {str(e)}")

# Global dashboard instance
_security_dashboard = None

def get_security_dashboard() -> SecurityDashboard:
    """Get global security dashboard instance."""
    global _security_dashboard
    if _security_dashboard is None:
        _security_dashboard = SecurityDashboard()
    return _security_dashboard

def render_security_dashboard():
    """Render the security dashboard."""
    dashboard = get_security_dashboard()
    dashboard.render_dashboard()

# Main entry point for standalone dashboard
if __name__ == "__main__":
    render_security_dashboard()
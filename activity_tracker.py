import os
import logging
import json
import hashlib
from datetime import datetime, timedelta
from typing import Optional, Dict, Any, List, Tuple, Union
from dataclasses import dataclass
from enum import Enum
import threading

from database import get_db_manager

# Configure logging
logger = logging.getLogger(__name__)

class ActionCategory(Enum):
    """Categories of actions for tracking"""
    AUTHENTICATION = "authentication"
    PAYMENT = "payment"
    SUBSCRIPTION = "subscription"
    ADMIN = "admin"
    SYSTEM = "system"
    DATA_ACCESS = "data_access"
    SECURITY = "security"
    USER_MANAGEMENT = "user_management"

class ActionResult(Enum):
    """Results of actions"""
    SUCCESS = "success"
    FAILURE = "failure"
    BLOCKED = "blocked"
    PENDING = "pending"
    CANCELLED = "cancelled"

@dataclass
class ActivityContext:
    """Context information for activity tracking"""
    user_id: Optional[int]
    action_type: str
    action_category: ActionCategory
    resource_type: Optional[str] = None
    resource_id: Optional[str] = None
    action_result: ActionResult = ActionResult.SUCCESS
    source_ip: Optional[str] = None
    user_agent: Optional[str] = None
    session_token: Optional[str] = None
    description: str = ""
    additional_data: Optional[Dict[str, Any]] = None
    risk_score: int = 0
    created_at: Optional[datetime] = None

class RiskCalculator:
    """
    Calculate risk scores for various activities.
    """
    
    # Base risk scores for different action types
    ACTION_RISK_SCORES = {
        # Authentication risks
        'login_success': 0,
        'login_failure': 5,
        'logout': 0,
        'password_change': 10,
        'password_reset_request': 5,
        'account_verification': 0,
        'two_factor_enable': -5,  # Negative = reduces risk
        'two_factor_disable': 15,
        
        # Payment risks
        'payment_attempt': 20,
        'payment_success': 10,
        'payment_failure': 25,
        'payment_refund': 15,
        'payment_dispute': 30,
        'card_add': 10,
        'card_remove': 5,
        
        # Subscription risks
        'subscription_create': 10,
        'subscription_cancel': 15,
        'subscription_upgrade': 5,
        'subscription_downgrade': 10,
        'subscription_pause': 10,
        'billing_address_change': 20,
        
        # Data access risks
        'data_export': 25,
        'bulk_download': 30,
        'sensitive_data_access': 20,
        'admin_panel_access': 25,
        
        # System risks
        'api_key_generate': 20,
        'api_key_revoke': 10,
        'webhook_create': 15,
        'integration_connect': 15,
        
        # Default for unknown actions
        'default': 10
    }
    
    @classmethod
    def calculate_risk_score(cls, action_type: str, action_result: ActionResult, 
                           additional_factors: Dict[str, Any] = None) -> int:
        """
        Calculate risk score for an activity.
        
        Args:
            action_type: Type of action performed
            action_result: Result of the action
            additional_factors: Additional risk factors
            
        Returns:
            Risk score (0-100)
        """
        base_score = cls.ACTION_RISK_SCORES.get(action_type, cls.ACTION_RISK_SCORES['default'])
        
        # Adjust based on result
        if action_result == ActionResult.FAILURE:
            base_score += 10
        elif action_result == ActionResult.BLOCKED:
            base_score += 20
        elif action_result == ActionResult.SUCCESS:
            base_score = max(0, base_score - 2)  # Slight reduction for success
        
        # Apply additional factors
        if additional_factors:
            # Geographic anomaly
            if additional_factors.get('geographic_anomaly'):
                base_score += 15
            
            # Time anomaly (unusual hours)
            if additional_factors.get('time_anomaly'):
                base_score += 10
            
            # Multiple rapid attempts
            if additional_factors.get('rapid_attempts'):
                base_score += 20
            
            # New device/browser
            if additional_factors.get('new_device'):
                base_score += 5
            
            # Large transaction amount
            if additional_factors.get('large_amount'):
                base_score += 15
            
            # VPN/Proxy usage
            if additional_factors.get('proxy_usage'):
                base_score += 10
        
        # Ensure score is within bounds
        return max(0, min(100, base_score))

class AnomalyDetector:
    """
    Detect anomalous patterns in user activity.
    """
    
    def __init__(self, db_manager):
        self.db = db_manager
    
    def detect_payment_anomalies(self, user_id: int, amount: float, 
                                currency: str = 'USD') -> Dict[str, Any]:
        """
        Detect anomalies in payment patterns.
        
        Args:
            user_id: User ID
            amount: Payment amount
            currency: Payment currency
            
        Returns:
            Dictionary containing anomaly information
        """
        anomalies = {
            'detected': False,
            'patterns': [],
            'risk_factors': {}
        }
        
        try:
            # Get user's payment history
            payment_history = self.db.execute_query(
                """
                SELECT action_type, additional_data, created_at
                FROM security_audit_log
                WHERE user_id = %s 
                AND action_category = 'payment'
                AND created_at > NOW() - INTERVAL '90 days'
                ORDER BY created_at DESC
                LIMIT 50
                """,
                (user_id,)
            )
            
            if not payment_history:
                # First payment - moderate risk
                anomalies['patterns'].append('first_payment')
                anomalies['risk_factors']['new_user_payment'] = True
                return anomalies
            
            # Extract payment amounts from history
            historical_amounts = []
            for record in payment_history:
                try:
                    additional_data = json.loads(record['additional_data'] or '{}')
                    hist_amount = additional_data.get('amount')
                    if hist_amount:
                        historical_amounts.append(float(hist_amount))
                except (json.JSONDecodeError, ValueError, TypeError):
                    continue
            
            if historical_amounts:
                avg_amount = sum(historical_amounts) / len(historical_amounts)
                max_amount = max(historical_amounts)
                
                # Check for unusually large amount
                if amount > avg_amount * 5 and amount > 100:  # 5x average and over $100
                    anomalies['detected'] = True
                    anomalies['patterns'].append('unusually_large_amount')
                    anomalies['risk_factors']['large_amount'] = True
                
                # Check for amount significantly higher than previous max
                if amount > max_amount * 2 and amount > max_amount + 500:
                    anomalies['detected'] = True
                    anomalies['patterns'].append('exceeds_historical_maximum')
                    anomalies['risk_factors']['exceeds_max'] = True
            
            # Check for rapid payment attempts
            recent_payments = [p for p in payment_history 
                             if (datetime.utcnow() - p['created_at']).total_seconds() < 3600]  # Last hour
            
            if len(recent_payments) > 3:
                anomalies['detected'] = True
                anomalies['patterns'].append('rapid_payment_attempts')
                anomalies['risk_factors']['rapid_attempts'] = True
            
            return anomalies
            
        except Exception as e:
            logger.error(f"Payment anomaly detection failed: {e}")
            return anomalies
    
    def detect_login_anomalies(self, user_id: int, source_ip: str, 
                              user_agent: str = None) -> Dict[str, Any]:
        """
        Detect anomalies in login patterns.
        
        Args:
            user_id: User ID
            source_ip: Source IP address
            user_agent: User agent string
            
        Returns:
            Dictionary containing anomaly information
        """
        anomalies = {
            'detected': False,
            'patterns': [],
            'risk_factors': {}
        }
        
        try:
            # Get recent login history
            login_history = self.db.execute_query(
                """
                SELECT source_ip, user_agent, created_at, additional_data
                FROM security_audit_log
                WHERE user_id = %s 
                AND action_category = 'authentication'
                AND action_type LIKE '%login%'
                AND created_at > NOW() - INTERVAL '30 days'
                ORDER BY created_at DESC
                LIMIT 20
                """,
                (user_id,)
            )
            
            if not login_history:
                return anomalies
            
            # Check for new IP address
            historical_ips = {record['source_ip'] for record in login_history}
            if source_ip not in historical_ips:
                anomalies['detected'] = True
                anomalies['patterns'].append('new_ip_address')
                anomalies['risk_factors']['new_ip'] = True
            
            # Check for new user agent (simplified check)
            if user_agent:
                historical_agents = {record['user_agent'] for record in login_history if record['user_agent']}
                if user_agent not in historical_agents:
                    anomalies['detected'] = True
                    anomalies['patterns'].append('new_device_or_browser')
                    anomalies['risk_factors']['new_device'] = True
            
            # Check for unusual login time
            current_hour = datetime.utcnow().hour
            historical_hours = []
            for record in login_history:
                if record['created_at']:
                    historical_hours.append(record['created_at'].hour)
            
            if historical_hours:
                # If current hour is not in usual login hours (considering timezone variations)
                common_hours = set(historical_hours)
                if len(common_hours) > 5 and current_hour not in common_hours:
                    # Allow for some timezone flexibility
                    nearby_hours = {(current_hour + offset) % 24 for offset in [-2, -1, 0, 1, 2]}
                    if not nearby_hours.intersection(common_hours):
                        anomalies['detected'] = True
                        anomalies['patterns'].append('unusual_login_time')
                        anomalies['risk_factors']['time_anomaly'] = True
            
            return anomalies
            
        except Exception as e:
            logger.error(f"Login anomaly detection failed: {e}")
            return anomalies

class ActivityTracker:
    """
    Comprehensive activity tracking and audit system.
    Logs user actions, detects anomalies, and maintains audit trails.
    """
    
    def __init__(self):
        """Initialize the activity tracker."""
        self.db = get_db_manager()
        self.risk_calculator = RiskCalculator()
        self.anomaly_detector = AnomalyDetector(self.db)
        
        # Configuration
        self.enable_anomaly_detection = os.getenv('ENABLE_ANOMALY_DETECTION', 'true').lower() == 'true'
        self.high_risk_threshold = int(os.getenv('HIGH_RISK_THRESHOLD', '50'))
        self.critical_risk_threshold = int(os.getenv('CRITICAL_RISK_THRESHOLD', '75'))
        
        # Thread safety
        self._lock = threading.Lock()
        
        logger.info("Activity tracker initialized successfully")
    
    def log_activity(self, user_id: Optional[int], action_type: str, action_category: str,
                    resource_type: str = None, resource_id: str = None, 
                    action_result: str = 'success', source_ip: str = None,
                    user_agent: str = None, session_token: str = None,
                    description: str = None, additional_data: Dict[str, Any] = None,
                    risk_score: int = None) -> Optional[int]:
        """
        Log an activity to the audit trail.
        
        Args:
            user_id: User ID (None for anonymous activities)
            action_type: Type of action (e.g., 'login', 'payment_attempt')
            action_category: Category of action
            resource_type: Type of resource affected
            resource_id: ID of the resource affected
            action_result: Result of the action
            source_ip: Source IP address
            user_agent: User agent string
            session_token: Session token
            description: Human-readable description
            additional_data: Additional structured data
            risk_score: Manual risk score override
            
        Returns:
            Activity log ID if successful, None otherwise
        """
        try:
            # Convert string enums to enum instances
            try:
                category = ActionCategory(action_category)
                result = ActionResult(action_result)
            except ValueError as e:
                logger.warning(f"Invalid enum value: {e}")
                category = ActionCategory.SYSTEM
                result = ActionResult.SUCCESS
            
            # Calculate risk score if not provided
            if risk_score is None:
                additional_factors = {}
                
                # Detect anomalies and add risk factors
                if self.enable_anomaly_detection and user_id:
                    if category == ActionCategory.PAYMENT:
                        payment_amount = (additional_data or {}).get('amount', 0)
                        if payment_amount:
                            payment_anomalies = self.anomaly_detector.detect_payment_anomalies(
                                user_id, float(payment_amount)
                            )
                            if payment_anomalies['detected']:
                                additional_factors.update(payment_anomalies['risk_factors'])
                    
                    elif category == ActionCategory.AUTHENTICATION and action_type.endswith('login'):
                        if source_ip:
                            login_anomalies = self.anomaly_detector.detect_login_anomalies(
                                user_id, source_ip, user_agent
                            )
                            if login_anomalies['detected']:
                                additional_factors.update(login_anomalies['risk_factors'])
                
                risk_score = self.risk_calculator.calculate_risk_score(
                    action_type, result, additional_factors
                )
            
            # Ensure risk score is within bounds
            risk_score = max(0, min(100, risk_score))
            
            # Prepare description
            if not description:
                description = self._generate_description(action_type, action_category, result.value)
            
            # Log to database
            with self._lock:
                activity_id = self.db.execute_insert(
                    """
                    INSERT INTO security_audit_log 
                    (user_id, action_type, action_category, resource_type, resource_id, 
                     action_result, source_ip, user_agent, session_token, description, 
                     additional_data, risk_score, created_at)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (user_id, action_type, category.value, resource_type, resource_id,
                     result.value, source_ip, user_agent, session_token, description,
                     json.dumps(additional_data) if additional_data else None,
                     risk_score, datetime.utcnow())
                )
            
            # Handle high-risk activities
            if risk_score >= self.high_risk_threshold:
                self._handle_high_risk_activity(activity_id, risk_score, action_type, user_id)
            
            logger.info(f"Activity logged: {action_type} [risk: {risk_score}] - {description}")
            return activity_id
            
        except Exception as e:
            logger.error(f"Failed to log activity: {e}")
            return None
    
    def _generate_description(self, action_type: str, action_category: str, result: str) -> str:
        """Generate human-readable description for activity"""
        category_name = action_category.replace('_', ' ').title()
        action_name = action_type.replace('_', ' ').title()
        return f"{category_name}: {action_name} - {result.title()}"
    
    def _handle_high_risk_activity(self, activity_id: int, risk_score: int, 
                                  action_type: str, user_id: int = None):
        """Handle high-risk activities with additional security measures"""
        try:
            # Import here to avoid circular imports
            from security_monitor import get_security_monitor, SecurityEventType, SecuritySeverity
            
            security_monitor = get_security_monitor()
            
            # Determine severity based on risk score
            if risk_score >= self.critical_risk_threshold:
                severity = SecuritySeverity.CRITICAL
            else:
                severity = SecuritySeverity.HIGH
            
            # Log security event
            security_monitor.log_security_event(
                SecurityEventType.SUSPICIOUS_ACTIVITY,
                severity,
                user_id=user_id,
                description=f"High-risk activity detected: {action_type} (risk score: {risk_score})",
                additional_data={
                    'activity_id': activity_id,
                    'risk_score': risk_score,
                    'action_type': action_type
                }
            )
            
            logger.warning(f"High-risk activity detected: {action_type} (score: {risk_score})")
            
        except Exception as e:
            logger.error(f"Failed to handle high-risk activity: {e}")
    
    def log_authentication_activity(self, user_id: Optional[int], action_type: str,
                                   result: str, source_ip: str = None, 
                                   user_agent: str = None, session_token: str = None,
                                   additional_data: Dict[str, Any] = None) -> Optional[int]:
        """
        Log authentication-related activity.
        
        Args:
            user_id: User ID
            action_type: Authentication action type
            result: Authentication result
            source_ip: Source IP address
            user_agent: User agent string
            session_token: Session token
            additional_data: Additional context data
            
        Returns:
            Activity log ID if successful
        """
        return self.log_activity(
            user_id=user_id,
            action_type=action_type,
            action_category=ActionCategory.AUTHENTICATION.value,
            resource_type='user_account',
            resource_id=str(user_id) if user_id else None,
            action_result=result,
            source_ip=source_ip,
            user_agent=user_agent,
            session_token=session_token,
            additional_data=additional_data
        )
    
    def log_payment_activity(self, user_id: int, action_type: str, result: str,
                           amount: float = None, currency: str = 'USD',
                           payment_method: str = None, transaction_id: str = None,
                           source_ip: str = None, additional_data: Dict[str, Any] = None) -> Optional[int]:
        """
        Log payment-related activity.
        
        Args:
            user_id: User ID
            action_type: Payment action type
            result: Payment result
            amount: Payment amount
            currency: Payment currency
            payment_method: Payment method used
            transaction_id: Transaction identifier
            source_ip: Source IP address
            additional_data: Additional context data
            
        Returns:
            Activity log ID if successful
        """
        payment_data = additional_data or {}
        payment_data.update({
            'amount': amount,
            'currency': currency,
            'payment_method': payment_method,
            'transaction_id': transaction_id
        })
        
        return self.log_activity(
            user_id=user_id,
            action_type=action_type,
            action_category=ActionCategory.PAYMENT.value,
            resource_type='payment_transaction',
            resource_id=transaction_id,
            action_result=result,
            source_ip=source_ip,
            additional_data=payment_data
        )
    
    def log_subscription_activity(self, user_id: int, action_type: str, result: str,
                                subscription_id: str = None, plan_type: str = None,
                                amount: float = None, source_ip: str = None,
                                additional_data: Dict[str, Any] = None) -> Optional[int]:
        """
        Log subscription-related activity.
        
        Args:
            user_id: User ID
            action_type: Subscription action type
            result: Action result
            subscription_id: Subscription identifier
            plan_type: Type of subscription plan
            amount: Subscription amount
            source_ip: Source IP address
            additional_data: Additional context data
            
        Returns:
            Activity log ID if successful
        """
        subscription_data = additional_data or {}
        subscription_data.update({
            'subscription_id': subscription_id,
            'plan_type': plan_type,
            'amount': amount
        })
        
        return self.log_activity(
            user_id=user_id,
            action_type=action_type,
            action_category=ActionCategory.SUBSCRIPTION.value,
            resource_type='subscription',
            resource_id=subscription_id,
            action_result=result,
            source_ip=source_ip,
            additional_data=subscription_data
        )
    
    def log_admin_activity(self, admin_user_id: int, action_type: str, result: str,
                          target_resource: str = None, target_id: str = None,
                          source_ip: str = None, additional_data: Dict[str, Any] = None) -> Optional[int]:
        """
        Log administrative activity.
        
        Args:
            admin_user_id: Administrator user ID
            action_type: Administrative action type
            result: Action result
            target_resource: Resource being administered
            target_id: Target resource ID
            source_ip: Source IP address
            additional_data: Additional context data
            
        Returns:
            Activity log ID if successful
        """
        return self.log_activity(
            user_id=admin_user_id,
            action_type=action_type,
            action_category=ActionCategory.ADMIN.value,
            resource_type=target_resource,
            resource_id=target_id,
            action_result=result,
            source_ip=source_ip,
            additional_data=additional_data
        )
    
    def get_user_activity_summary(self, user_id: int, days: int = 30) -> Dict[str, Any]:
        """
        Get activity summary for a user.
        
        Args:
            user_id: User ID
            days: Number of days to look back
            
        Returns:
            Dictionary containing activity summary
        """
        try:
            since_date = datetime.utcnow() - timedelta(days=days)
            
            # Get activity counts by category
            activity_counts = self.db.execute_query(
                """
                SELECT action_category, action_result, COUNT(*) as count
                FROM security_audit_log
                WHERE user_id = %s AND created_at > %s
                GROUP BY action_category, action_result
                ORDER BY count DESC
                """,
                (user_id, since_date)
            )
            
            # Get risk statistics
            risk_stats = self.db.execute_query(
                """
                SELECT 
                    AVG(risk_score) as avg_risk,
                    MAX(risk_score) as max_risk,
                    COUNT(CASE WHEN risk_score >= %s THEN 1 END) as high_risk_count
                FROM security_audit_log
                WHERE user_id = %s AND created_at > %s
                """,
                (self.high_risk_threshold, user_id, since_date),
                fetch_one=True
            )
            
            # Get recent high-risk activities
            high_risk_activities = self.db.execute_query(
                """
                SELECT action_type, action_category, risk_score, created_at, description
                FROM security_audit_log
                WHERE user_id = %s AND created_at > %s AND risk_score >= %s
                ORDER BY risk_score DESC, created_at DESC
                LIMIT 10
                """,
                (user_id, since_date, self.high_risk_threshold)
            )
            
            return {
                'user_id': user_id,
                'period_days': days,
                'activity_counts': [dict(row) for row in activity_counts] if activity_counts else [],
                'risk_statistics': dict(risk_stats) if risk_stats else {},
                'high_risk_activities': [dict(row) for row in high_risk_activities] if high_risk_activities else [],
                'generated_at': datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Failed to get user activity summary: {e}")
            return {'error': str(e)}
    
    def get_system_activity_metrics(self, hours: int = 24) -> Dict[str, Any]:
        """
        Get system-wide activity metrics.
        
        Args:
            hours: Number of hours to look back
            
        Returns:
            Dictionary containing system activity metrics
        """
        try:
            since_time = datetime.utcnow() - timedelta(hours=hours)
            
            # Get activity counts by category
            category_counts = self.db.execute_query(
                """
                SELECT action_category, COUNT(*) as count
                FROM security_audit_log
                WHERE created_at > %s
                GROUP BY action_category
                ORDER BY count DESC
                """,
                (since_time,)
            )
            
            # Get failure rates by category
            failure_rates = self.db.execute_query(
                """
                SELECT 
                    action_category,
                    COUNT(*) as total,
                    COUNT(CASE WHEN action_result = 'failure' THEN 1 END) as failures,
                    ROUND(COUNT(CASE WHEN action_result = 'failure' THEN 1 END) * 100.0 / COUNT(*), 2) as failure_rate
                FROM security_audit_log
                WHERE created_at > %s
                GROUP BY action_category
                HAVING COUNT(*) > 0
                ORDER BY failure_rate DESC
                """,
                (since_time,)
            )
            
            # Get top risk activities
            top_risk_activities = self.db.execute_query(
                """
                SELECT action_type, action_category, COUNT(*) as count, AVG(risk_score) as avg_risk
                FROM security_audit_log
                WHERE created_at > %s AND risk_score >= %s
                GROUP BY action_type, action_category
                ORDER BY avg_risk DESC, count DESC
                LIMIT 10
                """,
                (since_time, self.high_risk_threshold)
            )
            
            # Get unique users active in period
            active_users = self.db.execute_query(
                """
                SELECT COUNT(DISTINCT user_id) as unique_users
                FROM security_audit_log
                WHERE created_at > %s AND user_id IS NOT NULL
                """,
                (since_time,),
                fetch_one=True
            )
            
            return {
                'period_hours': hours,
                'category_counts': [dict(row) for row in category_counts] if category_counts else [],
                'failure_rates': [dict(row) for row in failure_rates] if failure_rates else [],
                'top_risk_activities': [dict(row) for row in top_risk_activities] if top_risk_activities else [],
                'active_users': active_users['unique_users'] if active_users else 0,
                'generated_at': datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Failed to get system activity metrics: {e}")
            return {'error': str(e)}
    
    def cleanup_old_activities(self, retention_days: int = 365):
        """
        Clean up old activity records based on retention policy.
        
        Args:
            retention_days: Number of days to retain activities
        """
        try:
            cutoff_date = datetime.utcnow() - timedelta(days=retention_days)
            
            deleted_count = self.db.execute_update(
                "DELETE FROM security_audit_log WHERE created_at < %s",
                (cutoff_date,)
            )
            
            if deleted_count > 0:
                logger.info(f"Cleaned up {deleted_count} old activity records")
            
        except Exception as e:
            logger.error(f"Failed to cleanup old activities: {e}")

# Global activity tracker instance
_activity_tracker = None

def get_activity_tracker() -> ActivityTracker:
    """
    Get global activity tracker instance (singleton pattern).
    
    Returns:
        ActivityTracker instance
    """
    global _activity_tracker
    if _activity_tracker is None:
        _activity_tracker = ActivityTracker()
    return _activity_tracker

# Convenience functions for common activity logging
def log_user_login(user_id: int, success: bool, source_ip: str = None, 
                  user_agent: str = None, session_token: str = None) -> Optional[int]:
    """Log user login activity"""
    tracker = get_activity_tracker()
    return tracker.log_authentication_activity(
        user_id=user_id,
        action_type='login_success' if success else 'login_failure',
        result='success' if success else 'failure',
        source_ip=source_ip,
        user_agent=user_agent,
        session_token=session_token
    )

def log_user_logout(user_id: int, session_token: str = None, source_ip: str = None) -> Optional[int]:
    """Log user logout activity"""
    tracker = get_activity_tracker()
    return tracker.log_authentication_activity(
        user_id=user_id,
        action_type='logout',
        result='success',
        source_ip=source_ip,
        session_token=session_token
    )

def log_payment_attempt(user_id: int, amount: float, currency: str = 'USD',
                       success: bool = True, transaction_id: str = None,
                       source_ip: str = None) -> Optional[int]:
    """Log payment attempt activity"""
    tracker = get_activity_tracker()
    return tracker.log_payment_activity(
        user_id=user_id,
        action_type='payment_success' if success else 'payment_failure',
        result='success' if success else 'failure',
        amount=amount,
        currency=currency,
        transaction_id=transaction_id,
        source_ip=source_ip
    )
import os
import time
import logging
import hashlib
import ipaddress
import json
from datetime import datetime, timedelta
from typing import Optional, Dict, Any, List, Tuple, Set
from dataclasses import dataclass
from enum import Enum
from collections import defaultdict
import threading

from database import get_db_manager

# Configure logging
logger = logging.getLogger(__name__)

class SecurityEventType(Enum):
    """Enumeration of security event types"""
    SUSPICIOUS_ACTIVITY = "suspicious_activity"
    RATE_LIMIT_EXCEEDED = "rate_limit_exceeded"
    BLOCKED_IP = "blocked_ip"
    SQL_INJECTION_ATTEMPT = "sql_injection_attempt"
    XSS_ATTEMPT = "xss_attempt"
    BRUTE_FORCE_ATTACK = "brute_force_attack"
    MULTIPLE_FAILED_PAYMENTS = "multiple_failed_payments"
    RAPID_REQUESTS = "rapid_requests"
    UNAUTHORIZED_ACCESS = "unauthorized_access"
    UNUSUAL_LOCATION = "unusual_location"
    ACCOUNT_TAKEOVER_ATTEMPT = "account_takeover_attempt"

class SecuritySeverity(Enum):
    """Security event severity levels"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

@dataclass
class RateLimitRule:
    """Rate limiting rule configuration"""
    endpoint: str
    max_requests: int
    window_minutes: int
    identifier_type: str  # 'ip', 'user', 'session'
    action: str  # 'block', 'log', 'throttle'

@dataclass
class SecurityConfig:
    """Security monitoring configuration"""
    # Rate limiting
    default_rate_limits: Dict[str, RateLimitRule]
    
    # Failed login protection
    max_failed_login_attempts: int = 5
    login_lockout_duration_minutes: int = 15
    
    # IP blocking
    auto_block_ips: bool = True
    ip_block_threshold: int = 10  # failed attempts before auto-block
    ip_block_duration_hours: int = 24
    
    # Suspicious activity detection
    max_payment_failures_per_hour: int = 3
    max_requests_per_minute: int = 60
    
    # Security event retention
    security_event_retention_days: int = 90
    audit_log_retention_days: int = 365

class SecurityMonitor:
    """
    Enterprise-level security monitoring and protection system.
    Provides comprehensive protection against various attack vectors.
    """
    
    def __init__(self, config: Optional[SecurityConfig] = None):
        """
        Initialize the security monitor.
        
        Args:
            config: Security configuration, uses defaults if None
        """
        self.db = get_db_manager()
        self.config = config or self._get_default_config()
        
        # In-memory tracking for performance
        self._request_cache = defaultdict(list)  # Track recent requests
        self._blocked_ips = set()  # Cache of blocked IPs
        self._cache_lock = threading.Lock()
        
        # Load blocked IPs from database
        self._load_blocked_ips()
        
        logger.info("Security monitor initialized successfully")
    
    def _get_default_config(self) -> SecurityConfig:
        """Get default security configuration"""
        default_rate_limits = {
            'login': RateLimitRule('auth/login', 5, 5, 'ip', 'block'),
            'register': RateLimitRule('auth/register', 3, 10, 'ip', 'block'),
            'payment': RateLimitRule('payment/*', 10, 60, 'user', 'throttle'),
            'api_general': RateLimitRule('api/*', 100, 60, 'ip', 'throttle'),
            'export': RateLimitRule('export/*', 5, 60, 'user', 'block'),
        }
        
        return SecurityConfig(
            default_rate_limits=default_rate_limits,
            max_failed_login_attempts=int(os.getenv('MAX_FAILED_LOGIN_ATTEMPTS', '5')),
            login_lockout_duration_minutes=int(os.getenv('LOGIN_LOCKOUT_DURATION_MINUTES', '15')),
            auto_block_ips=os.getenv('AUTO_BLOCK_IPS', 'true').lower() == 'true',
            ip_block_threshold=int(os.getenv('IP_BLOCK_THRESHOLD', '10')),
            ip_block_duration_hours=int(os.getenv('IP_BLOCK_DURATION_HOURS', '24'))
        )
    
    def _load_blocked_ips(self):
        """Load currently blocked IPs from database"""
        try:
            blocked_ips = self.db.execute_query(
                """
                SELECT DISTINCT source_ip 
                FROM security_events 
                WHERE event_type = %s 
                AND created_at > NOW() - INTERVAL %s
                """,
                (SecurityEventType.BLOCKED_IP.value, f"{self.config.ip_block_duration_hours} hours")
            )
            
            with self._cache_lock:
                self._blocked_ips = {str(row['source_ip']) for row in blocked_ips if row['source_ip']}
            
            logger.info(f"Loaded {len(self._blocked_ips)} blocked IPs from database")
            
        except Exception as e:
            logger.error(f"Failed to load blocked IPs: {e}")
    
    def is_ip_blocked(self, ip_address: str) -> bool:
        """
        Check if an IP address is currently blocked.
        
        Args:
            ip_address: IP address to check
            
        Returns:
            True if IP is blocked, False otherwise
        """
        with self._cache_lock:
            return ip_address in self._blocked_ips
    
    def block_ip(self, ip_address: str, reason: str, duration_hours: Optional[int] = None) -> bool:
        """
        Block an IP address for suspicious activity.
        
        Args:
            ip_address: IP address to block
            reason: Reason for blocking
            duration_hours: Block duration, uses default if None
            
        Returns:
            True if successfully blocked, False otherwise
        """
        try:
            duration = duration_hours or self.config.ip_block_duration_hours
            
            # Add to in-memory cache
            with self._cache_lock:
                self._blocked_ips.add(ip_address)
            
            # Log security event
            self.log_security_event(
                SecurityEventType.BLOCKED_IP,
                SecuritySeverity.HIGH,
                source_ip=ip_address,
                description=f"IP blocked for {duration} hours. Reason: {reason}",
                additional_data={'duration_hours': duration, 'reason': reason}
            )
            
            logger.warning(f"Blocked IP {ip_address} for {duration} hours. Reason: {reason}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to block IP {ip_address}: {e}")
            return False
    
    def check_rate_limit(self, identifier: str, identifier_type: str, endpoint: str, 
                        custom_limit: Optional[RateLimitRule] = None) -> Tuple[bool, Dict[str, Any]]:
        """
        Check if a request violates rate limiting rules.
        
        Args:
            identifier: Request identifier (IP, user_id, etc.)
            identifier_type: Type of identifier ('ip', 'user', 'session')
            endpoint: API endpoint being accessed
            custom_limit: Custom rate limit rule, uses defaults if None
            
        Returns:
            Tuple of (is_allowed, rate_limit_info)
        """
        try:
            # Determine which rate limit rule to use
            rule = custom_limit
            if not rule:
                rule = self._get_rate_limit_rule(endpoint)
            
            if not rule:
                return True, {'rule': None, 'remaining': float('inf')}
            
            current_time = datetime.utcnow()
            window_start = current_time - timedelta(minutes=rule.window_minutes)
            
            # Check current request count in database
            request_count = self.db.execute_query(
                """
                SELECT COALESCE(SUM(request_count), 0) as total_requests
                FROM rate_limit_tracking 
                WHERE identifier = %s 
                AND identifier_type = %s 
                AND endpoint = %s 
                AND window_start >= %s
                AND (blocked_until IS NULL OR blocked_until <= %s)
                """,
                (identifier, identifier_type, endpoint, window_start, current_time),
                fetch_one=True
            )
            
            current_requests = request_count['total_requests'] if request_count else 0
            remaining_requests = max(0, rule.max_requests - current_requests)
            
            # Check if rate limit is exceeded
            if current_requests >= rule.max_requests:
                # Log rate limit violation
                self.log_security_event(
                    SecurityEventType.RATE_LIMIT_EXCEEDED,
                    SecuritySeverity.MEDIUM,
                    source_ip=identifier if identifier_type == 'ip' else None,
                    user_id=int(identifier) if identifier_type == 'user' and identifier.isdigit() else None,
                    endpoint=endpoint,
                    description=f"Rate limit exceeded: {current_requests}/{rule.max_requests} requests in {rule.window_minutes} minutes",
                    additional_data={
                        'identifier': identifier,
                        'identifier_type': identifier_type,
                        'rule': rule.__dict__
                    }
                )
                
                # Update rate limiting record
                self._update_rate_limit_record(identifier, identifier_type, endpoint, rule, exceeded=True)
                
                return False, {
                    'rule': rule.__dict__,
                    'current_requests': current_requests,
                    'remaining': 0,
                    'reset_time': window_start + timedelta(minutes=rule.window_minutes),
                    'blocked': True
                }
            
            # Update rate limiting record
            self._update_rate_limit_record(identifier, identifier_type, endpoint, rule, exceeded=False)
            
            return True, {
                'rule': rule.__dict__,
                'current_requests': current_requests + 1,
                'remaining': remaining_requests - 1,
                'reset_time': window_start + timedelta(minutes=rule.window_minutes),
                'blocked': False
            }
            
        except Exception as e:
            logger.error(f"Rate limit check failed for {identifier}: {e}")
            # Fail open for system availability
            return True, {'error': str(e)}
    
    def _get_rate_limit_rule(self, endpoint: str) -> Optional[RateLimitRule]:
        """Get appropriate rate limit rule for endpoint"""
        for rule_name, rule in self.config.default_rate_limits.items():
            if self._endpoint_matches_pattern(endpoint, rule.endpoint):
                return rule
        return None
    
    def _endpoint_matches_pattern(self, endpoint: str, pattern: str) -> bool:
        """Check if endpoint matches pattern (supports wildcards)"""
        if pattern.endswith('*'):
            return endpoint.startswith(pattern[:-1])
        return endpoint == pattern
    
    def _update_rate_limit_record(self, identifier: str, identifier_type: str, 
                                 endpoint: str, rule: RateLimitRule, exceeded: bool):
        """Update rate limiting tracking record"""
        try:
            current_time = datetime.utcnow()
            window_end = current_time + timedelta(minutes=rule.window_minutes)
            blocked_until = current_time + timedelta(hours=1) if exceeded and rule.action == 'block' else None
            
            self.db.execute_query(
                """
                INSERT INTO rate_limit_tracking 
                (identifier, identifier_type, endpoint, request_count, window_start, window_end, 
                 limit_exceeded, blocked_until, created_at, updated_at)
                VALUES (%s, %s, %s, 1, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (identifier, identifier_type, endpoint, window_start) 
                DO UPDATE SET
                request_count = rate_limit_tracking.request_count + 1,
                limit_exceeded = EXCLUDED.limit_exceeded,
                blocked_until = EXCLUDED.blocked_until,
                updated_at = EXCLUDED.updated_at
                """,
                (identifier, identifier_type, endpoint, current_time, window_end, 
                 exceeded, blocked_until, current_time, current_time),
                fetch_all=False
            )
            
        except Exception as e:
            logger.error(f"Failed to update rate limit record: {e}")
    
    def track_failed_login(self, email: str, source_ip: str, user_agent: str = None) -> Dict[str, Any]:
        """
        Track failed login attempt and implement brute force protection.
        
        Args:
            email: Email address attempted
            source_ip: Source IP address
            user_agent: User agent string
            
        Returns:
            Dict with attempt info and lockout status
        """
        try:
            current_time = datetime.utcnow()
            
            # Get or create failed login record
            existing_record = self.db.execute_query(
                "SELECT * FROM failed_login_attempts WHERE email = %s AND source_ip = %s",
                (email, source_ip),
                fetch_one=True
            )
            
            if existing_record:
                # Update existing record
                new_count = existing_record['attempt_count'] + 1
                
                # Check if account should be locked
                should_lock = new_count >= self.config.max_failed_login_attempts
                locked_until = None
                if should_lock:
                    locked_until = current_time + timedelta(minutes=self.config.login_lockout_duration_minutes)
                
                self.db.execute_query(
                    """
                    UPDATE failed_login_attempts 
                    SET attempt_count = %s, last_attempt_at = %s, locked_until = %s, updated_at = %s
                    WHERE id = %s
                    """,
                    (new_count, current_time, locked_until, current_time, existing_record['id']),
                    fetch_all=False
                )
                
                attempt_info = {
                    'attempt_count': new_count,
                    'locked': should_lock,
                    'locked_until': locked_until,
                    'remaining_attempts': max(0, self.config.max_failed_login_attempts - new_count)
                }
                
            else:
                # Create new record
                self.db.execute_query(
                    """
                    INSERT INTO failed_login_attempts 
                    (email, source_ip, user_agent, attempt_count, last_attempt_at)
                    VALUES (%s, %s, %s, 1, %s)
                    """,
                    (email, source_ip, user_agent, current_time),
                    fetch_all=False
                )
                
                attempt_info = {
                    'attempt_count': 1,
                    'locked': False,
                    'locked_until': None,
                    'remaining_attempts': self.config.max_failed_login_attempts - 1
                }
            
            # Log security event for brute force detection
            if attempt_info['attempt_count'] >= 3:
                severity = SecuritySeverity.HIGH if attempt_info['locked'] else SecuritySeverity.MEDIUM
                self.log_security_event(
                    SecurityEventType.BRUTE_FORCE_ATTACK,
                    severity,
                    source_ip=source_ip,
                    description=f"Multiple failed login attempts for {email}: {attempt_info['attempt_count']} attempts",
                    additional_data={
                        'email': email,
                        'attempt_count': attempt_info['attempt_count'],
                        'locked': attempt_info['locked']
                    }
                )
            
            # Check for IP blocking
            if self.config.auto_block_ips and attempt_info['attempt_count'] >= self.config.ip_block_threshold:
                self.block_ip(source_ip, f"Too many failed login attempts: {attempt_info['attempt_count']}")
            
            return attempt_info
            
        except Exception as e:
            logger.error(f"Failed to track login attempt: {e}")
            return {'error': str(e)}
    
    def clear_failed_login_attempts(self, email: str, source_ip: str = None):
        """
        Clear failed login attempts after successful login.
        
        Args:
            email: Email address to clear
            source_ip: Specific IP to clear, clears all if None
        """
        try:
            if source_ip:
                self.db.execute_query(
                    "DELETE FROM failed_login_attempts WHERE email = %s AND source_ip = %s",
                    (email, source_ip),
                    fetch_all=False
                )
            else:
                self.db.execute_query(
                    "DELETE FROM failed_login_attempts WHERE email = %s",
                    (email,),
                    fetch_all=False
                )
            
            logger.info(f"Cleared failed login attempts for {email}")
            
        except Exception as e:
            logger.error(f"Failed to clear login attempts: {e}")
    
    def is_account_locked(self, email: str, source_ip: str = None) -> Tuple[bool, Optional[datetime]]:
        """
        Check if an account is currently locked due to failed attempts.
        
        Args:
            email: Email address to check
            source_ip: Source IP address (optional)
            
        Returns:
            Tuple of (is_locked, locked_until_datetime)
        """
        try:
            current_time = datetime.utcnow()
            
            if source_ip:
                query = """
                    SELECT locked_until FROM failed_login_attempts 
                    WHERE email = %s AND source_ip = %s 
                    AND locked_until IS NOT NULL AND locked_until > %s
                """
                params = (email, source_ip, current_time)
            else:
                query = """
                    SELECT locked_until FROM failed_login_attempts 
                    WHERE email = %s 
                    AND locked_until IS NOT NULL AND locked_until > %s
                    ORDER BY locked_until DESC LIMIT 1
                """
                params = (email, current_time)
            
            result = self.db.execute_query(query, params, fetch_one=True)
            
            if result and result['locked_until']:
                return True, result['locked_until']
            
            return False, None
            
        except Exception as e:
            logger.error(f"Failed to check account lock status: {e}")
            return False, None
    
    def detect_suspicious_activity(self, user_id: Optional[int], source_ip: str, 
                                 activity_type: str, additional_data: Dict[str, Any] = None) -> bool:
        """
        Detect suspicious activity patterns.
        
        Args:
            user_id: User ID (optional)
            source_ip: Source IP address
            activity_type: Type of activity ('payment', 'login', 'api_access', etc.)
            additional_data: Additional context data
            
        Returns:
            True if suspicious activity detected, False otherwise
        """
        try:
            current_time = datetime.utcnow()
            suspicious = False
            
            # Check for rapid requests from same IP
            if activity_type in ['api_access', 'payment']:
                recent_requests = self.db.execute_query(
                    """
                    SELECT COUNT(*) as request_count
                    FROM security_audit_log 
                    WHERE source_ip = %s 
                    AND action_category = %s
                    AND created_at > %s
                    """,
                    (source_ip, activity_type, current_time - timedelta(minutes=1))
                )
                
                if recent_requests and recent_requests[0]['request_count'] > self.config.max_requests_per_minute:
                    suspicious = True
                    self.log_security_event(
                        SecurityEventType.RAPID_REQUESTS,
                        SecuritySeverity.MEDIUM,
                        source_ip=source_ip,
                        user_id=user_id,
                        description=f"Rapid {activity_type} requests detected: {recent_requests[0]['request_count']} in 1 minute",
                        additional_data={'request_count': recent_requests[0]['request_count'], 'activity_type': activity_type}
                    )
            
            # Check for multiple payment failures
            if activity_type == 'payment' and user_id:
                failed_payments = self.db.execute_query(
                    """
                    SELECT COUNT(*) as failure_count
                    FROM security_audit_log 
                    WHERE user_id = %s 
                    AND action_category = 'payment'
                    AND action_result = 'failure'
                    AND created_at > %s
                    """,
                    (user_id, current_time - timedelta(hours=1))
                )
                
                if failed_payments and failed_payments[0]['failure_count'] >= self.config.max_payment_failures_per_hour:
                    suspicious = True
                    self.log_security_event(
                        SecurityEventType.MULTIPLE_FAILED_PAYMENTS,
                        SecuritySeverity.HIGH,
                        source_ip=source_ip,
                        user_id=user_id,
                        description=f"Multiple payment failures: {failed_payments[0]['failure_count']} in 1 hour",
                        additional_data={'failure_count': failed_payments[0]['failure_count']}
                    )
            
            return suspicious
            
        except Exception as e:
            logger.error(f"Suspicious activity detection failed: {e}")
            return False
    
    def log_security_event(self, event_type: SecurityEventType, severity: SecuritySeverity,
                          source_ip: str = None, user_id: int = None, user_agent: str = None,
                          endpoint: str = None, description: str = None,
                          additional_data: Dict[str, Any] = None) -> Optional[int]:
        """
        Log a security event to the database.
        
        Args:
            event_type: Type of security event
            severity: Severity level
            source_ip: Source IP address
            user_id: User ID (if applicable)
            user_agent: User agent string
            endpoint: API endpoint
            description: Event description
            additional_data: Additional structured data
            
        Returns:
            Security event ID if successful, None otherwise
        """
        try:
            event_id = self.db.execute_insert(
                """
                INSERT INTO security_events 
                (event_type, severity, source_ip, user_id, user_agent, endpoint, description, additional_data)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (event_type.value, severity.value, source_ip, user_id, user_agent, 
                 endpoint, description, json.dumps(additional_data) if additional_data else None)
            )
            
            logger.info(f"Security event logged: {event_type.value} [{severity.value}] - {description}")
            return event_id
            
        except Exception as e:
            logger.error(f"Failed to log security event: {e}")
            return None
    
    def get_security_metrics(self, hours: int = 24) -> Dict[str, Any]:
        """
        Get security metrics for the specified time period.
        
        Args:
            hours: Number of hours to look back
            
        Returns:
            Dictionary containing security metrics
        """
        try:
            since_time = datetime.utcnow() - timedelta(hours=hours)
            
            # Get event counts by type
            event_counts = self.db.execute_query(
                """
                SELECT event_type, severity, COUNT(*) as count
                FROM security_events 
                WHERE created_at > %s
                GROUP BY event_type, severity
                ORDER BY count DESC
                """,
                (since_time,)
            )
            
            # Get blocked IPs count
            blocked_ips_count = self.db.execute_query(
                """
                SELECT COUNT(DISTINCT source_ip) as count
                FROM security_events 
                WHERE event_type = %s AND created_at > %s
                """,
                (SecurityEventType.BLOCKED_IP.value, since_time),
                fetch_one=True
            )
            
            # Get rate limit violations
            rate_limit_violations = self.db.execute_query(
                """
                SELECT COUNT(*) as count
                FROM rate_limit_tracking 
                WHERE limit_exceeded = true AND created_at > %s
                """,
                (since_time,),
                fetch_one=True
            )
            
            # Get failed login attempts
            failed_logins = self.db.execute_query(
                """
                SELECT COUNT(*) as count, COUNT(DISTINCT email) as unique_emails
                FROM failed_login_attempts 
                WHERE last_attempt_at > %s
                """,
                (since_time,),
                fetch_one=True
            )
            
            return {
                'period_hours': hours,
                'event_counts': [dict(row) for row in event_counts] if event_counts else [],
                'blocked_ips_count': blocked_ips_count['count'] if blocked_ips_count else 0,
                'rate_limit_violations': rate_limit_violations['count'] if rate_limit_violations else 0,
                'failed_login_attempts': failed_logins['count'] if failed_logins else 0,
                'unique_failed_emails': failed_logins['unique_emails'] if failed_logins else 0,
                'generated_at': datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Failed to get security metrics: {e}")
            return {'error': str(e)}
    
    def cleanup_old_records(self):
        """Clean up old security records based on retention policies"""
        try:
            current_time = datetime.utcnow()
            
            # Clean up old security events
            security_cutoff = current_time - timedelta(days=self.config.security_event_retention_days)
            deleted_events = self.db.execute_update(
                "DELETE FROM security_events WHERE created_at < %s",
                (security_cutoff,)
            )
            
            # Clean up old audit logs
            audit_cutoff = current_time - timedelta(days=self.config.audit_log_retention_days)
            deleted_audits = self.db.execute_update(
                "DELETE FROM security_audit_log WHERE created_at < %s",
                (audit_cutoff,)
            )
            
            # Clean up expired rate limit records
            rate_limit_cutoff = current_time - timedelta(hours=24)
            deleted_rate_limits = self.db.execute_update(
                "DELETE FROM rate_limit_tracking WHERE window_end < %s",
                (rate_limit_cutoff,)
            )
            
            # Clean up old failed login attempts (keep only last 7 days)
            login_cutoff = current_time - timedelta(days=7)
            deleted_logins = self.db.execute_update(
                "DELETE FROM failed_login_attempts WHERE last_attempt_at < %s",
                (login_cutoff,)
            )
            
            logger.info(f"Cleaned up old records: {deleted_events} events, {deleted_audits} audits, "
                       f"{deleted_rate_limits} rate limits, {deleted_logins} login attempts")
            
        except Exception as e:
            logger.error(f"Failed to cleanup old records: {e}")

# Global security monitor instance
_security_monitor = None

def get_security_monitor() -> SecurityMonitor:
    """
    Get global security monitor instance (singleton pattern).
    
    Returns:
        SecurityMonitor instance
    """
    global _security_monitor
    if _security_monitor is None:
        _security_monitor = SecurityMonitor()
    return _security_monitor
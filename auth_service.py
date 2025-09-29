import os
import jwt
import bcrypt
import secrets
import re
from datetime import datetime, timedelta
from typing import Optional, Dict, Any, Tuple
from email_validator import validate_email, EmailNotValidError
import logging

from database import (
    get_db_manager,
    create_user,
    get_user_by_email,
    get_user_by_id,
    create_user_session,
    get_session_by_token,
    delete_session,
    update_user_verification,
    cleanup_expired_sessions
)

# Import security components
from security_monitor import get_security_monitor
from activity_tracker import get_activity_tracker, log_user_login, log_user_logout
from security_utils import get_input_sanitizer

# Configure logging
logger = logging.getLogger(__name__)

class AuthenticationError(Exception):
    """Custom exception for authentication errors"""
    pass

class ValidationError(Exception):
    """Custom exception for validation errors"""
    pass

class AuthService:
    """
    Comprehensive authentication service for the Dubai AI Agent.
    Handles user registration, login, session management, and security.
    """
    
    def __init__(self):
        # JWT configuration
        self.jwt_secret = os.getenv("JWT_SECRET", "your-fallback-secret-key-change-this")
        self.jwt_algorithm = "HS256"
        self.session_duration_hours = 24 * 7  # 7 days
        
        # Password requirements
        self.min_password_length = 8
        self.max_password_length = 128
        
        # Security components integration
        self.security_monitor = get_security_monitor()
        self.activity_tracker = get_activity_tracker()
        self.input_sanitizer = get_input_sanitizer()
        
        # Legacy rate limiting (now handled by security_monitor)
        self.max_failed_attempts = 5
        self.lockout_duration_minutes = 15
    
    def validate_email_format(self, email: str) -> Tuple[bool, str]:
        """
        Validate email format and deliverability with security checks.
        
        Args:
            email: Email address to validate
            
        Returns:
            Tuple of (is_valid, sanitized_email_or_error)
        """
        try:
            # Security validation and sanitization
            is_valid, sanitized_email, error = self.input_sanitizer.validate_email(email)
            if not is_valid:
                return False, error
            
            return True, sanitized_email
        except Exception as e:
            logger.error(f"Email validation error: {e}")
            return False, "Email validation failed"
    
    def validate_password(self, password: str) -> Tuple[bool, str]:
        """
        Validate password strength and requirements.
        
        Args:
            password: Password to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if len(password) < self.min_password_length:
            return False, f"Password must be at least {self.min_password_length} characters long"
        
        if len(password) > self.max_password_length:
            return False, f"Password must be no more than {self.max_password_length} characters long"
        
        # Check for at least one uppercase, lowercase, digit, and special character
        if not re.search(r'[A-Z]', password):
            return False, "Password must contain at least one uppercase letter"
        
        if not re.search(r'[a-z]', password):
            return False, "Password must contain at least one lowercase letter"
        
        if not re.search(r'\d', password):
            return False, "Password must contain at least one digit"
        
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            return False, "Password must contain at least one special character"
        
        return True, ""
    
    def hash_password(self, password: str) -> str:
        """
        Hash password using bcrypt.
        
        Args:
            password: Plain text password
            
        Returns:
            Hashed password string
        """
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    
    def verify_password(self, password: str, password_hash: str) -> bool:
        """
        Verify password against hash.
        
        Args:
            password: Plain text password
            password_hash: Stored password hash
            
        Returns:
            True if password matches, False otherwise
        """
        try:
            return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))
        except Exception as e:
            logger.error(f"Password verification error: {e}")
            return False
    
    def generate_session_token(self, user_id: int, email: str) -> str:
        """
        Generate JWT session token.
        
        Args:
            user_id: User's ID
            email: User's email
            
        Returns:
            JWT token string
        """
        payload = {
            'user_id': user_id,
            'email': email,
            'exp': datetime.utcnow() + timedelta(hours=self.session_duration_hours),
            'iat': datetime.utcnow(),
            'jti': secrets.token_urlsafe(16)  # Unique token ID
        }
        
        return jwt.encode(payload, self.jwt_secret, algorithm=self.jwt_algorithm)
    
    def verify_session_token(self, token: str) -> Optional[Dict[str, Any]]:
        """
        Verify and decode JWT session token.
        
        Args:
            token: JWT token string
            
        Returns:
            Decoded token payload or None if invalid
        """
        try:
            payload = jwt.decode(token, self.jwt_secret, algorithms=[self.jwt_algorithm])
            
            # Additional verification - check if session exists in database
            session_data = get_session_by_token(token)
            if not session_data:
                logger.warning(f"JWT token valid but session not found in database for user {payload.get('user_id')}")
                return None
            
            return payload
        except jwt.ExpiredSignatureError:
            logger.info("JWT token has expired")
            return None
        except jwt.InvalidTokenError as e:
            logger.warning(f"Invalid JWT token: {e}")
            return None
    
    def check_rate_limit(self, email: str, source_ip: str = None) -> Tuple[bool, str]:
        """
        Check if user is rate limited due to failed login attempts using security monitor.
        
        Args:
            email: User's email
            source_ip: Source IP address
            
        Returns:
            Tuple of (is_allowed, error_message)
        """
        try:
            # Check account lockout status
            is_locked, locked_until = self.security_monitor.is_account_locked(email, source_ip)
            if is_locked:
                remaining_time = locked_until - datetime.utcnow()
                minutes_remaining = int(remaining_time.total_seconds() / 60)
                return False, f"Account temporarily locked. Please try again in {minutes_remaining} minutes."
            
            # Check IP blocking
            if source_ip and self.security_monitor.is_ip_blocked(source_ip):
                return False, "Access temporarily restricted from this location."
            
            # Check rate limiting for login endpoint
            if source_ip:
                allowed, rate_info = self.security_monitor.check_rate_limit(
                    source_ip, 'ip', 'auth/login'
                )
                if not allowed:
                    return False, "Too many login attempts. Please try again later."
            
            return True, ""
            
        except Exception as e:
            logger.error(f"Rate limit check failed: {e}")
            # Fail open for availability
            return True, ""
    
    def record_failed_attempt(self, email: str, source_ip: str = None, user_agent: str = None):
        """Record a failed login attempt using security monitor."""
        try:
            # Track failed login attempt
            attempt_info = self.security_monitor.track_failed_login(
                email=email, 
                source_ip=source_ip or 'unknown',
                user_agent=user_agent
            )
            
            # Log authentication failure
            self.activity_tracker.log_authentication_activity(
                user_id=None,  # Unknown user for failed attempt
                action_type='login_failure',
                result='failure',
                source_ip=source_ip,
                user_agent=user_agent,
                additional_data={
                    'email': email,
                    'attempt_count': attempt_info.get('attempt_count', 1),
                    'locked': attempt_info.get('locked', False)
                }
            )
            
            logger.warning(f"Failed login attempt recorded for {email} from {source_ip}")
            
        except Exception as e:
            logger.error(f"Failed to record login attempt: {e}")
    
    def clear_failed_attempts(self, email: str, source_ip: str = None):
        """Clear failed attempts for successful login."""
        try:
            self.security_monitor.clear_failed_login_attempts(email, source_ip)
            logger.info(f"Cleared failed login attempts for {email}")
        except Exception as e:
            logger.error(f"Failed to clear login attempts: {e}")
    
    def register_user(self, email: str, password: str, first_name: str = None, last_name: str = None, 
                     require_verification: bool = False, terms_accepted: bool = False, 
                     privacy_accepted: bool = False) -> Tuple[bool, str, Optional[int]]:
        """
        Register a new user.
        
        Args:
            email: User's email address
            password: User's password
            first_name: User's first name (optional)
            last_name: User's last name (optional)
            require_verification: Whether email verification is required
            
        Returns:
            Tuple of (success, message, user_id)
        """
        try:
            # Validate email
            is_valid_email, email_or_error = self.validate_email_format(email)
            if not is_valid_email:
                return False, email_or_error, None
            
            normalized_email = email_or_error.lower()
            
            # Validate password
            is_valid_password, password_error = self.validate_password(password)
            if not is_valid_password:
                return False, password_error, None
            
            # Check if user already exists
            existing_user = get_user_by_email(normalized_email)
            if existing_user:
                return False, "An account with this email already exists", None
            
            # Hash password
            password_hash = self.hash_password(password)
            
            # Generate verification token if required
            verification_token = None
            if require_verification:
                verification_token = secrets.token_urlsafe(32)
            
            # Create user
            user_id = create_user(
                email=normalized_email,
                password_hash=password_hash,
                first_name=first_name,
                last_name=last_name,
                verification_token=verification_token
            )
            
            success_message = "Account created successfully"
            if require_verification:
                success_message += ". Please check your email for verification instructions."
            
            # Record legal acceptances if provided
            if terms_accepted or privacy_accepted:
                try:
                    from gdpr_compliance import get_gdpr_service
                    gdpr_service = get_gdpr_service()
                    
                    if terms_accepted:
                        gdpr_service.record_legal_acceptance(
                            user_id, 'terms_of_service', '1.0', 'registration'
                        )
                    
                    if privacy_accepted:
                        gdpr_service.record_legal_acceptance(
                            user_id, 'privacy_policy', '1.0', 'registration'
                        )
                        
                    logger.info(f"Legal acceptances recorded for user {user_id}")
                except ImportError:
                    logger.warning("GDPR compliance service not available for legal acceptance tracking")
                except Exception as e:
                    logger.error(f"Failed to record legal acceptances: {e}")
            
            logger.info(f"User registered successfully: {normalized_email} (ID: {user_id})")
            return True, success_message, user_id
            
        except Exception as e:
            logger.error(f"User registration failed: {e}")
            return False, "Registration failed. Please try again.", None
    
    def login_user(self, email: str, password: str, source_ip: str = None, 
                  user_agent: str = None) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        """
        Authenticate user login with comprehensive security monitoring.
        
        Args:
            email: User's email
            password: User's password
            source_ip: Source IP address
            user_agent: User agent string
            
        Returns:
            Tuple of (success, message, user_data_with_token)
        """
        try:
            # Validate and sanitize email input
            is_valid_email, email_result = self.validate_email_format(email)
            if not is_valid_email:
                return False, email_result, None
            
            normalized_email = email_result.lower()
            
            # Check rate limiting and security restrictions
            is_allowed, security_message = self.check_rate_limit(normalized_email, source_ip)
            if not is_allowed:
                return False, security_message, None
            
            # Get user from database
            user = get_user_by_email(normalized_email)
            if not user:
                self.record_failed_attempt(normalized_email, source_ip, user_agent)
                return False, "Invalid email or password", None
            
            # Verify password
            if not self.verify_password(password, user['password_hash']):
                self.record_failed_attempt(normalized_email, source_ip, user_agent)
                return False, "Invalid email or password", None
            
            # Check if user is verified (if verification was required)
            if user.get('verification_token') is not None and not user.get('is_verified', False):
                return False, "Please verify your email address before logging in", None
            
            # Clear failed attempts on successful login
            self.clear_failed_attempts(normalized_email, source_ip)
            
            # Generate session token
            session_token = self.generate_session_token(user['id'], user['email'])
            
            # Store session in database
            expires_at = datetime.utcnow() + timedelta(hours=self.session_duration_hours)
            create_user_session(user['id'], session_token, expires_at)
            
            # Log successful authentication
            self.activity_tracker.log_authentication_activity(
                user_id=user['id'],
                action_type='login_success',
                result='success',
                source_ip=source_ip,
                user_agent=user_agent,
                session_token=session_token,
                additional_data={
                    'email': normalized_email,
                    'session_duration_hours': self.session_duration_hours
                }
            )
            
            # Prepare user data for return (excluding sensitive info)
            user_data = {
                'id': user['id'],
                'email': user['email'],
                'first_name': user.get('first_name'),
                'last_name': user.get('last_name'),
                'is_verified': user.get('is_verified', False),
                'session_token': session_token,
                'created_at': user.get('created_at')
            }
            
            logger.info(f"User logged in successfully: {normalized_email} from {source_ip}")
            return True, "Login successful", user_data
            
        except Exception as e:
            logger.error(f"Login failed: {e}")
            return False, "Login failed. Please try again.", None
    
    def logout_user(self, session_token: str, user_id: int = None, 
                   source_ip: str = None) -> Tuple[bool, str]:
        """
        Logout user by invalidating session with activity tracking.
        
        Args:
            session_token: User's session token
            user_id: User ID (if known)
            source_ip: Source IP address
            
        Returns:
            Tuple of (success, message)
        """
        try:
            # Get user info from session if not provided
            if not user_id:
                session_data = get_session_by_token(session_token)
                if session_data:
                    user_id = session_data.get('user_id')
            
            # Delete session
            if delete_session(session_token):
                # Log logout activity
                if user_id:
                    self.activity_tracker.log_authentication_activity(
                        user_id=user_id,
                        action_type='logout',
                        result='success',
                        source_ip=source_ip,
                        session_token=session_token,
                        additional_data={'logout_method': 'explicit'}
                    )
                
                logger.info(f"User {user_id} logged out successfully from {source_ip}")
                return True, "Logged out successfully"
            else:
                return False, "Session not found"
        except Exception as e:
            logger.error(f"Logout failed: {e}")
            return False, "Logout failed"
    
    def get_current_user(self, session_token: str) -> Optional[Dict[str, Any]]:
        """
        Get current user data from session token.
        
        Args:
            session_token: User's session token
            
        Returns:
            User data dictionary or None if invalid session
        """
        try:
            # Verify JWT token
            payload = self.verify_session_token(session_token)
            if not payload:
                return None
            
            # Get fresh user data from database
            user = get_user_by_id(payload['user_id'])
            if not user:
                return None
            
            # Return user data (excluding sensitive info)
            return {
                'id': user['id'],
                'email': user['email'],
                'first_name': user.get('first_name'),
                'last_name': user.get('last_name'),
                'is_verified': user.get('is_verified', False),
                'created_at': user.get('created_at')
            }
            
        except Exception as e:
            logger.error(f"Get current user failed: {e}")
            return None
    
    def verify_email(self, verification_token: str) -> Tuple[bool, str]:
        """
        Verify user email with verification token.
        
        Args:
            verification_token: Email verification token
            
        Returns:
            Tuple of (success, message)
        """
        try:
            db = get_db_manager()
            
            # Find user with verification token
            query = "SELECT id FROM users WHERE verification_token = %s AND is_verified = FALSE"
            result = db.execute_query(query, (verification_token,), fetch_one=True)
            
            if not result:
                return False, "Invalid or expired verification token"
            
            # Update user verification status
            if update_user_verification(result['id'], True):
                logger.info(f"Email verified for user ID: {result['id']}")
                return True, "Email verified successfully"
            else:
                return False, "Verification failed"
                
        except Exception as e:
            logger.error(f"Email verification failed: {e}")
            return False, "Verification failed"
    
    def change_password(self, user_id: int, current_password: str, new_password: str) -> Tuple[bool, str]:
        """
        Change user password.
        
        Args:
            user_id: User's ID
            current_password: Current password
            new_password: New password
            
        Returns:
            Tuple of (success, message)
        """
        try:
            # Get user
            user = get_user_by_id(user_id)
            if not user:
                return False, "User not found"
            
            # Verify current password
            if not self.verify_password(current_password, user['password_hash']):
                return False, "Current password is incorrect"
            
            # Validate new password
            is_valid, error_message = self.validate_password(new_password)
            if not is_valid:
                return False, error_message
            
            # Hash new password
            new_password_hash = self.hash_password(new_password)
            
            # Update password in database
            db = get_db_manager()
            query = "UPDATE users SET password_hash = %s, updated_at = CURRENT_TIMESTAMP WHERE id = %s"
            affected_rows = db.execute_update(query, (new_password_hash, user_id))
            
            if affected_rows > 0:
                logger.info(f"Password changed for user ID: {user_id}")
                return True, "Password changed successfully"
            else:
                return False, "Password change failed"
                
        except Exception as e:
            logger.error(f"Password change failed: {e}")
            return False, "Password change failed"
    
    def cleanup_sessions(self):
        """Clean up expired sessions."""
        try:
            cleanup_expired_sessions()
            logger.info("Expired sessions cleaned up")
        except Exception as e:
            logger.error(f"Session cleanup failed: {e}")

# Global auth service instance
_auth_service = None

def get_auth_service() -> AuthService:
    """
    Get global auth service instance (singleton pattern).
    
    Returns:
        AuthService instance
    """
    global _auth_service
    if _auth_service is None:
        _auth_service = AuthService()
    return _auth_service
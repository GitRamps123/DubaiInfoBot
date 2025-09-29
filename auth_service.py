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
        
        # Rate limiting
        self.failed_attempts = {}
        self.max_failed_attempts = 5
        self.lockout_duration_minutes = 15
    
    def validate_email_format(self, email: str) -> Tuple[bool, str]:
        """
        Validate email format and deliverability.
        
        Args:
            email: Email address to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        try:
            # Basic validation and normalization
            validated_email = validate_email(email)
            return True, validated_email.email
        except EmailNotValidError as e:
            return False, f"Invalid email format: {str(e)}"
    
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
    
    def check_rate_limit(self, email: str) -> Tuple[bool, str]:
        """
        Check if user is rate limited due to failed login attempts.
        
        Args:
            email: User's email
            
        Returns:
            Tuple of (is_allowed, error_message)
        """
        if email not in self.failed_attempts:
            return True, ""
        
        attempts_data = self.failed_attempts[email]
        current_time = datetime.now()
        
        # Check if lockout period has expired
        if current_time > attempts_data['locked_until']:
            del self.failed_attempts[email]
            return True, ""
        
        # Check if max attempts exceeded
        if attempts_data['count'] >= self.max_failed_attempts:
            remaining_time = attempts_data['locked_until'] - current_time
            minutes_remaining = int(remaining_time.total_seconds() / 60)
            return False, f"Too many failed attempts. Please try again in {minutes_remaining} minutes."
        
        return True, ""
    
    def record_failed_attempt(self, email: str):
        """Record a failed login attempt for rate limiting."""
        current_time = datetime.now()
        
        if email not in self.failed_attempts:
            self.failed_attempts[email] = {'count': 0, 'locked_until': current_time}
        
        self.failed_attempts[email]['count'] += 1
        self.failed_attempts[email]['locked_until'] = current_time + timedelta(minutes=self.lockout_duration_minutes)
    
    def clear_failed_attempts(self, email: str):
        """Clear failed attempts for successful login."""
        if email in self.failed_attempts:
            del self.failed_attempts[email]
    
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
    
    def login_user(self, email: str, password: str) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        """
        Authenticate user login.
        
        Args:
            email: User's email
            password: User's password
            
        Returns:
            Tuple of (success, message, user_data_with_token)
        """
        try:
            normalized_email = email.lower()
            
            # Check rate limiting
            is_allowed, rate_limit_message = self.check_rate_limit(normalized_email)
            if not is_allowed:
                return False, rate_limit_message, None
            
            # Get user from database
            user = get_user_by_email(normalized_email)
            if not user:
                self.record_failed_attempt(normalized_email)
                return False, "Invalid email or password", None
            
            # Verify password
            if not self.verify_password(password, user['password_hash']):
                self.record_failed_attempt(normalized_email)
                return False, "Invalid email or password", None
            
            # Check if user is verified (if verification was required)
            if user.get('verification_token') is not None and not user.get('is_verified', False):
                return False, "Please verify your email address before logging in", None
            
            # Clear failed attempts on successful login
            self.clear_failed_attempts(normalized_email)
            
            # Generate session token
            session_token = self.generate_session_token(user['id'], user['email'])
            
            # Store session in database
            expires_at = datetime.utcnow() + timedelta(hours=self.session_duration_hours)
            create_user_session(user['id'], session_token, expires_at)
            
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
            
            logger.info(f"User logged in successfully: {normalized_email}")
            return True, "Login successful", user_data
            
        except Exception as e:
            logger.error(f"Login failed: {e}")
            return False, "Login failed. Please try again.", None
    
    def logout_user(self, session_token: str) -> Tuple[bool, str]:
        """
        Logout user by invalidating session.
        
        Args:
            session_token: User's session token
            
        Returns:
            Tuple of (success, message)
        """
        try:
            if delete_session(session_token):
                logger.info("User logged out successfully")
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
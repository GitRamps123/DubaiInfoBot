import os
import time
import logging
import functools
import threading
import json
import gzip
from datetime import datetime, timedelta
from typing import Optional, Dict, Any, List, Callable, Union
from dataclasses import dataclass
from contextlib import contextmanager
import streamlit as st
import streamlit.components.v1 as components

from security_monitor import get_security_monitor, SecurityEventType, SecuritySeverity
from security_utils import get_input_sanitizer, get_csrf_protection
from activity_tracker import get_activity_tracker

# Configure logging
logger = logging.getLogger(__name__)

@dataclass
class SecurityHeaders:
    """Configuration for HTTP security headers"""
    content_security_policy: str = (
        "default-src 'self'; "
        "script-src 'self' 'unsafe-inline' 'unsafe-eval' https://cdn.jsdelivr.net https://unpkg.com; "
        "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
        "font-src 'self' https://fonts.gstatic.com; "
        "img-src 'self' data: https:; "
        "connect-src 'self' https:; "
        "frame-ancestors 'none'; "
        "base-uri 'self'; "
        "form-action 'self'"
    )
    
    strict_transport_security: str = "max-age=31536000; includeSubDomains; preload"
    x_content_type_options: str = "nosniff"
    x_frame_options: str = "DENY"
    x_xss_protection: str = "1; mode=block"
    referrer_policy: str = "strict-origin-when-cross-origin"
    permissions_policy: str = (
        "geolocation=(), microphone=(), camera=(), "
        "payment=(), usb=(), magnetometer=(), gyroscope=()"
    )
    
    # Custom headers for API security
    x_rate_limit_enabled: bool = True
    x_security_monitoring: bool = True

@dataclass
class RequestContext:
    """Context information for a request"""
    request_id: str
    start_time: float
    user_id: Optional[int] = None
    session_token: Optional[str] = None
    source_ip: str = "unknown"
    user_agent: str = "unknown"
    endpoint: str = "unknown"
    request_size: int = 0
    additional_data: Dict[str, Any] = None

class SecurityMiddleware:
    """
    Enterprise-level security middleware for Streamlit applications.
    Provides HTTP security headers, request monitoring, and audit trails.
    """
    
    def __init__(self, config: Optional[SecurityHeaders] = None):
        """
        Initialize security middleware.
        
        Args:
            config: Security headers configuration
        """
        self.config = config or SecurityHeaders()
        self.security_monitor = get_security_monitor()
        self.activity_tracker = get_activity_tracker()
        self.input_sanitizer = get_input_sanitizer()
        self.csrf_protection = get_csrf_protection()
        
        # Request tracking
        self._active_requests = {}
        self._request_lock = threading.Lock()
        
        # Configuration
        self.max_request_size = int(os.getenv('MAX_REQUEST_SIZE', '10485760'))  # 10MB
        self.request_timeout = int(os.getenv('REQUEST_TIMEOUT', '30'))  # 30 seconds
        self.enable_compression = os.getenv('ENABLE_COMPRESSION', 'true').lower() == 'true'
        
        logger.info("Security middleware initialized")
    
    def inject_security_headers(self):
        """
        Inject security headers into Streamlit application.
        This should be called early in the app lifecycle.
        """
        try:
            # Create JavaScript to set security headers via meta tags
            security_js = f"""
            <script>
                // Set security headers via meta tags for client-side protection
                const metaTags = [
                    {{'name': 'Content-Security-Policy', 'content': '{self.config.content_security_policy}'}},
                    {{'name': 'X-Content-Type-Options', 'content': '{self.config.x_content_type_options}'}},
                    {{'name': 'X-Frame-Options', 'content': '{self.config.x_frame_options}'}},
                    {{'name': 'X-XSS-Protection', 'content': '{self.config.x_xss_protection}'}},
                    {{'name': 'Referrer-Policy', 'content': '{self.config.referrer_policy}'}},
                    {{'name': 'Permissions-Policy', 'content': '{self.config.permissions_policy}'}}
                ];
                
                metaTags.forEach(tag => {{
                    const meta = document.createElement('meta');
                    if (tag.name) meta.setAttribute('name', tag.name);
                    if (tag.content) meta.setAttribute('content', tag.content);
                    document.head.appendChild(meta);
                }});
                
                // Additional security configurations
                if (window.location.protocol === 'https:') {{
                    const hsts = document.createElement('meta');
                    hsts.setAttribute('http-equiv', 'Strict-Transport-Security');
                    hsts.setAttribute('content', '{self.config.strict_transport_security}');
                    document.head.appendChild(hsts);
                }}
                
                // Disable right-click context menu in production
                if (window.location.hostname !== 'localhost') {{
                    document.addEventListener('contextmenu', e => e.preventDefault());
                }}
                
                // Security monitoring client-side
                window.securityMonitor = {{
                    logEvent: function(eventType, data) {{
                        console.log('Security Event:', eventType, data);
                        // Could send to backend for logging
                    }}
                }};
                
                console.log('Security headers and client-side protection initialized');
            </script>
            """
            
            # Inject into Streamlit
            components.html(security_js, height=0)
            
            logger.info("Security headers injected successfully")
            
        except Exception as e:
            logger.error(f"Failed to inject security headers: {e}")
    
    @contextmanager
    def request_context(self, endpoint: str = "streamlit_app", user_id: int = None, 
                       additional_data: Dict[str, Any] = None):
        """
        Context manager for request monitoring and security.
        
        Args:
            endpoint: Endpoint identifier
            user_id: User ID if authenticated
            additional_data: Additional context data
        """
        import uuid
        import streamlit as st
        
        request_id = str(uuid.uuid4())[:8]
        start_time = time.time()
        
        # Get request metadata
        source_ip = self._get_client_ip()
        user_agent = self._get_user_agent()
        session_token = st.session_state.get('session_token')
        
        context = RequestContext(
            request_id=request_id,
            start_time=start_time,
            user_id=user_id,
            session_token=session_token,
            source_ip=source_ip,
            user_agent=user_agent,
            endpoint=endpoint,
            additional_data=additional_data or {}
        )
        
        # Security checks before processing request
        if not self._pre_request_security_check(context):
            logger.warning(f"Request {request_id} blocked by security check")
            st.error("Request blocked for security reasons")
            return
        
        # Track active request
        with self._request_lock:
            self._active_requests[request_id] = context
        
        try:
            logger.info(f"Request started: {request_id} - {endpoint}")
            yield context
            
            # Log successful request
            self._log_request_completion(context, success=True)
            
        except Exception as e:
            logger.error(f"Request {request_id} failed: {e}")
            self._log_request_completion(context, success=False, error=str(e))
            raise
        
        finally:
            # Clean up
            with self._request_lock:
                self._active_requests.pop(request_id, None)
            
            duration = time.time() - start_time
            logger.info(f"Request completed: {request_id} - {duration:.3f}s")
    
    def _pre_request_security_check(self, context: RequestContext) -> bool:
        """
        Perform security checks before processing request.
        
        Args:
            context: Request context
            
        Returns:
            True if request should be allowed, False if blocked
        """
        try:
            # Check if IP is blocked
            if self.security_monitor.is_ip_blocked(context.source_ip):
                self.security_monitor.log_security_event(
                    SecurityEventType.BLOCKED_IP,
                    SecuritySeverity.MEDIUM,
                    source_ip=context.source_ip,
                    endpoint=context.endpoint,
                    description="Blocked IP attempted to access application"
                )
                return False
            
            # Rate limiting check
            allowed, rate_info = self.security_monitor.check_rate_limit(
                context.source_ip, 'ip', context.endpoint
            )
            
            if not allowed:
                logger.warning(f"Rate limit exceeded for {context.source_ip} on {context.endpoint}")
                return False
            
            # Check for suspicious activity
            if context.user_id:
                suspicious = self.security_monitor.detect_suspicious_activity(
                    context.user_id, context.source_ip, 'api_access', 
                    {'endpoint': context.endpoint}
                )
                if suspicious:
                    logger.warning(f"Suspicious activity detected for user {context.user_id}")
            
            return True
            
        except Exception as e:
            logger.error(f"Security check failed: {e}")
            # Fail open for availability
            return True
    
    def _log_request_completion(self, context: RequestContext, success: bool, error: str = None):
        """Log request completion to audit trail"""
        try:
            duration = time.time() - context.start_time
            
            # Log to activity tracker
            self.activity_tracker.log_activity(
                user_id=context.user_id,
                action_type='api_request',
                action_category='system',
                resource_type='endpoint',
                resource_id=context.endpoint,
                action_result='success' if success else 'failure',
                source_ip=context.source_ip,
                user_agent=context.user_agent,
                session_token=context.session_token,
                description=f"Request to {context.endpoint} {'completed' if success else 'failed'}",
                additional_data={
                    'request_id': context.request_id,
                    'duration_seconds': duration,
                    'error': error,
                    **context.additional_data
                },
                risk_score=10 if error else 0
            )
            
        except Exception as e:
            logger.error(f"Failed to log request completion: {e}")
    
    def _get_client_ip(self) -> str:
        """Get client IP address from Streamlit context"""
        try:
            # Try to get from Streamlit session info
            if hasattr(st, 'runtime') and hasattr(st.runtime, 'get_instance'):
                runtime = st.runtime.get_instance()
                if runtime and hasattr(runtime, 'session_manager'):
                    # This is implementation dependent and may not work
                    pass
            
            # Fallback to environment variables that might be set by reverse proxy
            return (os.getenv('HTTP_X_FORWARDED_FOR', '').split(',')[0].strip() or
                   os.getenv('HTTP_X_REAL_IP', '') or
                   os.getenv('REMOTE_ADDR', 'unknown'))
        except Exception:
            return 'unknown'
    
    def _get_user_agent(self) -> str:
        """Get user agent from request headers"""
        try:
            return os.getenv('HTTP_USER_AGENT', 'unknown')
        except Exception:
            return 'unknown'
    
    def secure_form_wrapper(self, form_key: str, csrf_protection: bool = True):
        """
        Decorator for securing Streamlit forms with CSRF protection.
        
        Args:
            form_key: Unique form identifier
            csrf_protection: Whether to enable CSRF protection
        """
        def decorator(func: Callable):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                with self.request_context(f"form_{form_key}"):
                    # Generate CSRF token if protection is enabled
                    if csrf_protection:
                        session_id = st.session_state.get('session_token', 'anonymous')
                        csrf_token = self.csrf_protection.generate_csrf_token(session_id)
                        
                        # Store token in session state
                        if f'csrf_token_{form_key}' not in st.session_state:
                            st.session_state[f'csrf_token_{form_key}'] = csrf_token
                    
                    # Call the original function
                    result = func(*args, **kwargs)
                    
                    return result
            return wrapper
        return decorator
    
    def validate_form_submission(self, form_key: str, submitted_token: str = None) -> bool:
        """
        Validate form submission with CSRF protection.
        
        Args:
            form_key: Form identifier
            submitted_token: CSRF token from form submission
            
        Returns:
            True if validation passes, False otherwise
        """
        try:
            # Get stored CSRF token
            stored_token = st.session_state.get(f'csrf_token_{form_key}')
            if not stored_token:
                logger.warning(f"No CSRF token found for form {form_key}")
                return False
            
            # Validate CSRF token
            session_id = st.session_state.get('session_token', 'anonymous')
            if not self.csrf_protection.validate_csrf_token(stored_token, session_id):
                logger.warning(f"Invalid CSRF token for form {form_key}")
                return False
            
            # Clear used token
            if f'csrf_token_{form_key}' in st.session_state:
                del st.session_state[f'csrf_token_{form_key}']
            
            return True
            
        except Exception as e:
            logger.error(f"Form validation error: {e}")
            return False
    
    def secure_input_handler(self, input_type: str = 'string', max_length: int = 255, 
                            required: bool = True, pattern: str = None):
        """
        Decorator for secure input handling with validation and sanitization.
        
        Args:
            input_type: Type of input ('string', 'email', 'url', 'integer')
            max_length: Maximum input length
            required: Whether input is required
            pattern: Regex pattern for validation
        """
        def decorator(func: Callable):
            @functools.wraps(func)
            def wrapper(input_value, *args, **kwargs):
                try:
                    # Input validation based on type
                    if input_type == 'string':
                        from security_utils import ParameterValidator
                        is_valid, sanitized, error = ParameterValidator.validate_string_parameter(
                            input_value, max_length, pattern, required
                        )
                        if not is_valid:
                            st.error(f"Invalid input: {error}")
                            return None
                        input_value = sanitized
                    
                    elif input_type == 'email':
                        is_valid, sanitized, error = self.input_sanitizer.validate_email(input_value)
                        if not is_valid:
                            st.error(f"Invalid email: {error}")
                            return None
                        input_value = sanitized
                    
                    elif input_type == 'url':
                        is_valid, sanitized, error = self.input_sanitizer.validate_url(input_value)
                        if not is_valid:
                            st.error(f"Invalid URL: {error}")
                            return None
                        input_value = sanitized
                    
                    elif input_type == 'integer':
                        from security_utils import ParameterValidator
                        is_valid, converted, error = ParameterValidator.validate_integer(input_value)
                        if not is_valid:
                            st.error(f"Invalid number: {error}")
                            return None
                        input_value = converted
                    
                    # Call original function with sanitized input
                    return func(input_value, *args, **kwargs)
                    
                except Exception as e:
                    logger.error(f"Input handling error: {e}")
                    st.error("Input processing failed")
                    return None
            
            return wrapper
        return decorator
    
    def monitor_file_upload(self, allowed_types: List[str] = None, max_size: int = None):
        """
        Decorator for secure file upload monitoring.
        
        Args:
            allowed_types: List of allowed file types
            max_size: Maximum file size in bytes
        """
        def decorator(func: Callable):
            @functools.wraps(func)
            def wrapper(uploaded_file, *args, **kwargs):
                if uploaded_file is None:
                    return func(uploaded_file, *args, **kwargs)
                
                try:
                    from security_utils import get_file_validator
                    validator = get_file_validator()
                    
                    # Read file content
                    file_content = uploaded_file.read()
                    uploaded_file.seek(0)  # Reset for downstream processing
                    
                    # Validate file
                    is_valid, validation_info = validator.validate_upload(
                        file_content, uploaded_file.name, allowed_types
                    )
                    
                    if not is_valid:
                        errors = validation_info.get('errors', [])
                        st.error(f"File upload validation failed: {'; '.join(errors)}")
                        
                        # Log security event
                        self.security_monitor.log_security_event(
                            SecurityEventType.SUSPICIOUS_ACTIVITY,
                            SecuritySeverity.MEDIUM,
                            description=f"Invalid file upload attempt: {uploaded_file.name}",
                            additional_data={
                                'filename': uploaded_file.name,
                                'file_size': len(file_content),
                                'validation_errors': errors
                            }
                        )
                        return None
                    
                    # Log successful upload
                    logger.info(f"File upload validated: {uploaded_file.name} ({len(file_content)} bytes)")
                    
                    return func(uploaded_file, *args, **kwargs)
                    
                except Exception as e:
                    logger.error(f"File upload monitoring error: {e}")
                    st.error("File upload processing failed")
                    return None
            
            return wrapper
        return decorator
    
    def get_security_status(self) -> Dict[str, Any]:
        """
        Get current security status and metrics.
        
        Returns:
            Dictionary containing security status information
        """
        try:
            with self._request_lock:
                active_requests = len(self._active_requests)
                oldest_request = None
                if self._active_requests:
                    oldest_time = min(req.start_time for req in self._active_requests.values())
                    oldest_request = time.time() - oldest_time
            
            return {
                'security_headers_enabled': True,
                'csrf_protection_enabled': True,
                'rate_limiting_enabled': True,
                'input_validation_enabled': True,
                'file_upload_validation_enabled': True,
                'active_requests': active_requests,
                'oldest_request_age_seconds': oldest_request,
                'max_request_size_mb': self.max_request_size / (1024 * 1024),
                'request_timeout_seconds': self.request_timeout,
                'compression_enabled': self.enable_compression,
                'generated_at': datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Failed to get security status: {e}")
            return {'error': str(e)}
    
    def cleanup_expired_requests(self):
        """Clean up expired or stale requests"""
        try:
            current_time = time.time()
            expired_requests = []
            
            with self._request_lock:
                for request_id, context in list(self._active_requests.items()):
                    if current_time - context.start_time > self.request_timeout:
                        expired_requests.append(request_id)
                        del self._active_requests[request_id]
            
            if expired_requests:
                logger.warning(f"Cleaned up {len(expired_requests)} expired requests")
                
                # Log security event for potential DoS attempts
                if len(expired_requests) > 10:
                    self.security_monitor.log_security_event(
                        SecurityEventType.SUSPICIOUS_ACTIVITY,
                        SecuritySeverity.MEDIUM,
                        description=f"Multiple expired requests detected: {len(expired_requests)}",
                        additional_data={'expired_count': len(expired_requests)}
                    )
            
        except Exception as e:
            logger.error(f"Failed to cleanup expired requests: {e}")

class StreamlitSecurityWrapper:
    """
    Streamlit-specific security wrapper that integrates security middleware
    with Streamlit's unique execution model.
    """
    
    def __init__(self, middleware: SecurityMiddleware):
        self.middleware = middleware
    
    def secure_page(self, page_title: str = None, require_auth: bool = True, 
                   enable_csrf: bool = True):
        """
        Secure page wrapper for Streamlit pages.
        
        Args:
            page_title: Page title for context
            require_auth: Whether authentication is required
            enable_csrf: Whether to enable CSRF protection
        """
        def decorator(func: Callable):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                # Inject security headers
                self.middleware.inject_security_headers()
                
                # Get user context
                user_id = st.session_state.get('user_data', {}).get('id') if require_auth else None
                authenticated = st.session_state.get('authenticated', False)
                
                # Check authentication if required
                if require_auth and not authenticated:
                    st.error("Authentication required")
                    st.stop()
                
                # Use request context
                with self.middleware.request_context(
                    endpoint=page_title or func.__name__,
                    user_id=user_id
                ):
                    return func(*args, **kwargs)
            
            return wrapper
        return decorator
    
    def secure_form(self, form_key: str, csrf_protection: bool = True):
        """Secure form wrapper"""
        return self.middleware.secure_form_wrapper(form_key, csrf_protection)
    
    def secure_input(self, input_type: str = 'string', **validation_kwargs):
        """Secure input wrapper"""
        return self.middleware.secure_input_handler(input_type, **validation_kwargs)
    
    def secure_file_upload(self, allowed_types: List[str] = None, max_size: int = None):
        """Secure file upload wrapper"""
        return self.middleware.monitor_file_upload(allowed_types, max_size)

# Global middleware instance
_security_middleware = None
_streamlit_security_wrapper = None

def get_security_middleware() -> SecurityMiddleware:
    """Get global security middleware instance"""
    global _security_middleware
    if _security_middleware is None:
        _security_middleware = SecurityMiddleware()
    return _security_middleware

def get_streamlit_security_wrapper() -> StreamlitSecurityWrapper:
    """Get Streamlit security wrapper instance"""
    global _streamlit_security_wrapper
    if _streamlit_security_wrapper is None:
        middleware = get_security_middleware()
        _streamlit_security_wrapper = StreamlitSecurityWrapper(middleware)
    return _streamlit_security_wrapper

# Convenience functions for common security operations
def inject_security_headers():
    """Inject security headers into the current Streamlit app"""
    middleware = get_security_middleware()
    middleware.inject_security_headers()

def secure_request_context(endpoint: str, user_id: int = None, additional_data: Dict[str, Any] = None):
    """Context manager for secure request handling"""
    middleware = get_security_middleware()
    return middleware.request_context(endpoint, user_id, additional_data)

def get_security_status() -> Dict[str, Any]:
    """Get current security status"""
    middleware = get_security_middleware()
    return middleware.get_security_status()
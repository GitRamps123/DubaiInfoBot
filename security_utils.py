import re
import html
import secrets
import hashlib
import mimetypes
import base64
import logging
import json
import urllib.parse
from typing import Optional, Dict, Any, List, Tuple, Union
from datetime import datetime, timedelta
from pathlib import Path
import magic
import bleach
from email_validator import validate_email, EmailNotValidError

from security_monitor import get_security_monitor, SecurityEventType, SecuritySeverity

# Configure logging
logger = logging.getLogger(__name__)

class SecurityValidationError(Exception):
    """Custom exception for security validation errors"""
    pass

class InputSanitizer:
    """
    Comprehensive input sanitization and validation utilities.
    Provides protection against XSS, injection attacks, and malicious content.
    """
    
    # XSS protection - allowed HTML tags and attributes
    ALLOWED_HTML_TAGS = {
        'p', 'br', 'strong', 'em', 'u', 'ol', 'ul', 'li', 'blockquote',
        'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'a', 'img'
    }
    
    ALLOWED_HTML_ATTRIBUTES = {
        'a': ['href', 'title'],
        'img': ['src', 'alt', 'title', 'width', 'height'],
        '*': ['class']
    }
    
    # SQL injection patterns
    SQL_INJECTION_PATTERNS = [
        r'(\b(SELECT|INSERT|UPDATE|DELETE|DROP|CREATE|ALTER|EXEC|UNION|SCRIPT)\b)',
        r'(--|#|/\*|\*/)',
        r'(\b(OR|AND)\s+\d+\s*=\s*\d+)',
        r'(\bUNION\s+SELECT\b)',
        r'(\bINTO\s+OUTFILE\b)',
        r'(\bLOAD_FILE\s*\()',
        r'(\bINTO\s+DUMPFILE\b)',
        r'(\bSCRIPT\s*>)',
        r'(xp_cmdshell|sp_executesql)',
        r'(\\x[0-9a-fA-F]{2})',  # Hex encoding (fixed escape sequence)
        r'(%[0-9a-fA-F]{2})',     # URL encoding of suspicious chars
    ]
    
    # XSS patterns
    XSS_PATTERNS = [
        r'<\s*script[^>]*>.*?</\s*script\s*>',
        r'<\s*img[^>]*on\w+\s*=',
        r'<\s*iframe[^>]*>',
        r'<\s*object[^>]*>',
        r'<\s*embed[^>]*>',
        r'<\s*form[^>]*>',
        r'javascript\s*:',
        r'vbscript\s*:',
        r'data\s*:\s*text/html',
        r'on\w+\s*=\s*["\']',  # Event handlers
        r'expression\s*\(',    # CSS expressions
        r'url\s*\(\s*["\']?\s*javascript:',
        r'@import\s+["\']?\s*javascript:',
    ]
    
    # Path traversal patterns
    PATH_TRAVERSAL_PATTERNS = [
        r'\.\./',
        r'\.\.\\',
        r'%2e%2e%2f',
        r'%2e%2e%5c',
        r'%c0%ae',
        r'%c1%9c',
    ]
    
    def __init__(self):
        self.security_monitor = get_security_monitor()
    
    def sanitize_string(self, input_str: str, max_length: Optional[int] = None, 
                       allow_html: bool = False, strict: bool = True) -> str:
        """
        Sanitize string input to prevent XSS and injection attacks.
        
        Args:
            input_str: Input string to sanitize
            max_length: Maximum allowed length
            allow_html: Whether to allow safe HTML tags
            strict: Whether to use strict sanitization
            
        Returns:
            Sanitized string
            
        Raises:
            SecurityValidationError: If input contains malicious content
        """
        if not isinstance(input_str, str):
            raise SecurityValidationError("Input must be a string")
        
        # Check for null bytes
        if '\x00' in input_str:
            raise SecurityValidationError("Null bytes not allowed in input")
        
        # Length validation
        if max_length and len(input_str) > max_length:
            raise SecurityValidationError(f"Input exceeds maximum length of {max_length}")
        
        # Detect and log potential attacks
        self._detect_attack_patterns(input_str)
        
        # Normalize unicode
        sanitized = input_str.strip()
        
        if allow_html:
            # Use bleach for safe HTML sanitization
            sanitized = bleach.clean(
                sanitized,
                tags=self.ALLOWED_HTML_TAGS,
                attributes=self.ALLOWED_HTML_ATTRIBUTES,
                strip=True,
                strip_comments=True
            )
        else:
            # HTML encode for safety
            sanitized = html.escape(sanitized, quote=True)
        
        if strict:
            # Additional strict filtering
            sanitized = self._strict_filter(sanitized)
        
        return sanitized
    
    def _detect_attack_patterns(self, input_str: str):
        """Detect and log potential attack patterns"""
        input_lower = input_str.lower()
        
        # Check for SQL injection patterns
        for pattern in self.SQL_INJECTION_PATTERNS:
            if re.search(pattern, input_lower, re.IGNORECASE):
                self.security_monitor.log_security_event(
                    SecurityEventType.SQL_INJECTION_ATTEMPT,
                    SecuritySeverity.HIGH,
                    description=f"SQL injection pattern detected: {pattern}",
                    additional_data={'input_sample': input_str[:200], 'pattern': pattern}
                )
                logger.warning(f"SQL injection attempt detected: {pattern}")
                break
        
        # Check for XSS patterns
        for pattern in self.XSS_PATTERNS:
            if re.search(pattern, input_lower, re.IGNORECASE | re.DOTALL):
                self.security_monitor.log_security_event(
                    SecurityEventType.XSS_ATTEMPT,
                    SecuritySeverity.HIGH,
                    description=f"XSS pattern detected: {pattern}",
                    additional_data={'input_sample': input_str[:200], 'pattern': pattern}
                )
                logger.warning(f"XSS attempt detected: {pattern}")
                break
    
    def _strict_filter(self, input_str: str) -> str:
        """Apply strict filtering for high-security contexts"""
        # Remove control characters except newlines and tabs
        sanitized = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]', '', input_str)
        
        # Remove suspicious unicode characters
        sanitized = re.sub(r'[\u200B-\u200F\u2028-\u2029\u202A-\u202E\u2060-\u206F]', '', sanitized)
        
        return sanitized
    
    def validate_email(self, email: str) -> Tuple[bool, str, Optional[str]]:
        """
        Validate and sanitize email address.
        
        Args:
            email: Email address to validate
            
        Returns:
            Tuple of (is_valid, sanitized_email, error_message)
        """
        try:
            # Basic sanitization
            email = email.strip().lower()
            
            # Check for malicious patterns
            self._detect_attack_patterns(email)
            
            # Validate using email-validator
            validated = validate_email(email)
            return True, validated.email, None
            
        except EmailNotValidError as e:
            return False, email, str(e)
        except SecurityValidationError as e:
            return False, email, str(e)
        except Exception as e:
            logger.error(f"Email validation error: {e}")
            return False, email, "Email validation failed"
    
    def validate_url(self, url: str, allowed_schemes: List[str] = None) -> Tuple[bool, str, Optional[str]]:
        """
        Validate and sanitize URL.
        
        Args:
            url: URL to validate
            allowed_schemes: List of allowed URL schemes
            
        Returns:
            Tuple of (is_valid, sanitized_url, error_message)
        """
        try:
            if allowed_schemes is None:
                allowed_schemes = ['http', 'https']
            
            # Basic sanitization
            url = url.strip()
            
            # Check for malicious patterns
            self._detect_attack_patterns(url)
            
            # Parse URL
            parsed = urllib.parse.urlparse(url)
            
            # Validate scheme
            if parsed.scheme.lower() not in allowed_schemes:
                return False, url, f"URL scheme '{parsed.scheme}' not allowed"
            
            # Check for suspicious patterns
            if any(pattern in url.lower() for pattern in ['javascript:', 'data:', 'vbscript:']):
                return False, url, "Suspicious URL scheme detected"
            
            # Reconstruct clean URL
            clean_url = urllib.parse.urlunparse(parsed)
            return True, clean_url, None
            
        except Exception as e:
            logger.error(f"URL validation error: {e}")
            return False, url, "URL validation failed"
    
    def validate_filename(self, filename: str) -> Tuple[bool, str, Optional[str]]:
        """
        Validate and sanitize filename.
        
        Args:
            filename: Filename to validate
            
        Returns:
            Tuple of (is_valid, sanitized_filename, error_message)
        """
        try:
            # Basic validation
            if not filename or len(filename) > 255:
                return False, filename, "Invalid filename length"
            
            # Check for path traversal
            for pattern in self.PATH_TRAVERSAL_PATTERNS:
                if re.search(pattern, filename, re.IGNORECASE):
                    return False, filename, "Path traversal attempt detected"
            
            # Remove dangerous characters
            sanitized = re.sub(r'[<>:"/\\|?*\x00-\x1f]', '_', filename)
            sanitized = sanitized.strip('. ')
            
            # Ensure filename is not empty after sanitization
            if not sanitized:
                return False, filename, "Filename becomes empty after sanitization"
            
            return True, sanitized, None
            
        except Exception as e:
            logger.error(f"Filename validation error: {e}")
            return False, filename, "Filename validation failed"
    
    def sanitize_json_input(self, json_str: str, max_depth: int = 10, max_keys: int = 100) -> Tuple[bool, Optional[Dict], Optional[str]]:
        """
        Safely parse and validate JSON input.
        
        Args:
            json_str: JSON string to parse
            max_depth: Maximum nesting depth allowed
            max_keys: Maximum number of keys allowed
            
        Returns:
            Tuple of (is_valid, parsed_json, error_message)
        """
        try:
            # Basic validation
            if len(json_str) > 10000:  # 10KB limit
                return False, None, "JSON input too large"
            
            # Parse JSON
            parsed = json.loads(json_str)
            
            # Validate structure
            if not self._validate_json_structure(parsed, max_depth, max_keys):
                return False, None, "JSON structure validation failed"
            
            # Sanitize string values
            sanitized = self._sanitize_json_values(parsed)
            
            return True, sanitized, None
            
        except json.JSONDecodeError as e:
            return False, None, f"Invalid JSON: {str(e)}"
        except Exception as e:
            logger.error(f"JSON validation error: {e}")
            return False, None, "JSON validation failed"
    
    def _validate_json_structure(self, obj: Any, max_depth: int, max_keys: int, current_depth: int = 0) -> bool:
        """Recursively validate JSON structure"""
        if current_depth > max_depth:
            return False
        
        if isinstance(obj, dict):
            if len(obj) > max_keys:
                return False
            return all(self._validate_json_structure(v, max_depth, max_keys, current_depth + 1) for v in obj.values())
        
        elif isinstance(obj, list):
            if len(obj) > max_keys:
                return False
            return all(self._validate_json_structure(item, max_depth, max_keys, current_depth + 1) for item in obj)
        
        elif isinstance(obj, str):
            return len(obj) <= 1000  # Individual string limit
        
        return True
    
    def _sanitize_json_values(self, obj: Any) -> Any:
        """Recursively sanitize JSON values"""
        if isinstance(obj, dict):
            return {k: self._sanitize_json_values(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [self._sanitize_json_values(item) for item in obj]
        elif isinstance(obj, str):
            return self.sanitize_string(obj, max_length=1000, allow_html=False, strict=True)
        else:
            return obj

class CSRFProtection:
    """
    CSRF (Cross-Site Request Forgery) protection utilities.
    """
    
    def __init__(self, session_manager=None):
        self.session_manager = session_manager
        self.token_lifetime = timedelta(hours=4)
    
    def generate_csrf_token(self, session_id: str = None) -> str:
        """
        Generate a CSRF token for the current session.
        
        Args:
            session_id: Session identifier
            
        Returns:
            CSRF token string
        """
        # Generate random token
        token = secrets.token_urlsafe(32)
        
        # Add timestamp and session binding
        timestamp = int(datetime.utcnow().timestamp())
        payload = f"{token}:{timestamp}:{session_id or 'anonymous'}"
        
        # Create HMAC signature
        secret_key = self._get_csrf_secret()
        signature = hashlib.sha256(f"{payload}:{secret_key}".encode()).hexdigest()
        
        return f"{payload}:{signature}"
    
    def validate_csrf_token(self, token: str, session_id: str = None) -> bool:
        """
        Validate a CSRF token.
        
        Args:
            token: CSRF token to validate
            session_id: Session identifier
            
        Returns:
            True if token is valid, False otherwise
        """
        try:
            # Parse token
            parts = token.split(':')
            if len(parts) != 4:
                return False
            
            token_value, timestamp_str, token_session_id, signature = parts
            
            # Validate session binding
            expected_session = session_id or 'anonymous'
            if token_session_id != expected_session:
                return False
            
            # Check token expiration
            timestamp = int(timestamp_str)
            token_time = datetime.fromtimestamp(timestamp)
            if datetime.utcnow() - token_time > self.token_lifetime:
                return False
            
            # Validate signature
            payload = f"{token_value}:{timestamp_str}:{token_session_id}"
            secret_key = self._get_csrf_secret()
            expected_signature = hashlib.sha256(f"{payload}:{secret_key}".encode()).hexdigest()
            
            return secrets.compare_digest(signature, expected_signature)
            
        except Exception as e:
            logger.error(f"CSRF token validation error: {e}")
            return False
    
    def _get_csrf_secret(self) -> str:
        """Get CSRF secret key"""
        # Use environment variable or generate one
        import os
        secret = os.getenv('CSRF_SECRET_KEY')
        if not secret:
            # Generate a fallback secret (not recommended for production)
            secret = 'fallback-csrf-secret-change-this-in-production'
            logger.warning("Using fallback CSRF secret - set CSRF_SECRET_KEY environment variable")
        return secret

class FileUploadValidator:
    """
    Secure file upload validation and scanning.
    """
    
    # Allowed file types and their MIME types
    ALLOWED_FILE_TYPES = {
        'image': {
            'extensions': ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp'],
            'mime_types': ['image/jpeg', 'image/png', 'image/gif', 'image/webp', 'image/bmp'],
            'max_size': 10 * 1024 * 1024  # 10MB
        },
        'document': {
            'extensions': ['.pdf', '.doc', '.docx', '.txt', '.rtf'],
            'mime_types': ['application/pdf', 'application/msword', 
                          'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
                          'text/plain', 'application/rtf'],
            'max_size': 50 * 1024 * 1024  # 50MB
        },
        'archive': {
            'extensions': ['.zip', '.rar', '.7z', '.tar', '.gz'],
            'mime_types': ['application/zip', 'application/x-rar-compressed',
                          'application/x-7z-compressed', 'application/x-tar',
                          'application/gzip'],
            'max_size': 100 * 1024 * 1024  # 100MB
        }
    }
    
    # Dangerous file patterns
    DANGEROUS_PATTERNS = [
        b'<script',
        b'javascript:',
        b'vbscript:',
        b'<?php',
        b'<%',
        b'<html',
        b'<iframe',
        b'<object',
        b'<embed',
        b'\x00',  # Null bytes
    ]
    
    def __init__(self):
        self.security_monitor = get_security_monitor()
    
    def validate_upload(self, file_content: bytes, filename: str, 
                       allowed_types: List[str] = None) -> Tuple[bool, Dict[str, Any]]:
        """
        Comprehensive file upload validation.
        
        Args:
            file_content: File content as bytes
            filename: Original filename
            allowed_types: List of allowed file types
            
        Returns:
            Tuple of (is_valid, validation_info)
        """
        validation_info = {
            'filename': filename,
            'size': len(file_content),
            'errors': [],
            'warnings': []
        }
        
        try:
            # Filename validation
            is_valid_name, sanitized_name, name_error = InputSanitizer().validate_filename(filename)
            if not is_valid_name:
                validation_info['errors'].append(f"Invalid filename: {name_error}")
                return False, validation_info
            
            validation_info['sanitized_filename'] = sanitized_name
            
            # File size validation
            if len(file_content) == 0:
                validation_info['errors'].append("Empty file not allowed")
                return False, validation_info
            
            if len(file_content) > 500 * 1024 * 1024:  # 500MB absolute limit
                validation_info['errors'].append("File too large (max 500MB)")
                return False, validation_info
            
            # Determine file type
            file_extension = Path(filename).suffix.lower()
            detected_type = None
            
            for type_name, config in self.ALLOWED_FILE_TYPES.items():
                if file_extension in config['extensions']:
                    detected_type = type_name
                    break
            
            if not detected_type:
                validation_info['errors'].append(f"File type not allowed: {file_extension}")
                return False, validation_info
            
            # Check if type is allowed
            if allowed_types and detected_type not in allowed_types:
                validation_info['errors'].append(f"File type '{detected_type}' not allowed in this context")
                return False, validation_info
            
            validation_info['detected_type'] = detected_type
            type_config = self.ALLOWED_FILE_TYPES[detected_type]
            
            # Size limit for detected type
            if len(file_content) > type_config['max_size']:
                max_mb = type_config['max_size'] / (1024 * 1024)
                validation_info['errors'].append(f"File too large for {detected_type} (max {max_mb}MB)")
                return False, validation_info
            
            # MIME type validation using python-magic
            try:
                detected_mime = magic.from_buffer(file_content[:1024], mime=True)
                validation_info['detected_mime'] = detected_mime
                
                if detected_mime not in type_config['mime_types']:
                    validation_info['warnings'].append(f"MIME type mismatch: detected {detected_mime}")
            except Exception as e:
                validation_info['warnings'].append(f"MIME detection failed: {e}")
            
            # Content scanning for malicious patterns
            if self._scan_malicious_content(file_content):
                validation_info['errors'].append("Malicious content detected")
                return False, validation_info
            
            # Additional type-specific validation
            if detected_type == 'image':
                if not self._validate_image_content(file_content):
                    validation_info['errors'].append("Invalid image content")
                    return False, validation_info
            
            return True, validation_info
            
        except Exception as e:
            logger.error(f"File validation error: {e}")
            validation_info['errors'].append("File validation failed")
            return False, validation_info
    
    def _scan_malicious_content(self, content: bytes) -> bool:
        """Scan file content for malicious patterns"""
        # Check first 4KB for dangerous patterns
        scan_content = content[:4096].lower()
        
        for pattern in self.DANGEROUS_PATTERNS:
            if pattern in scan_content:
                logger.warning(f"Dangerous pattern detected in file: {pattern}")
                return True
        
        return False
    
    def _validate_image_content(self, content: bytes) -> bool:
        """Additional validation for image files"""
        try:
            # Check for valid image headers
            image_headers = {
                b'\xFF\xD8\xFF': 'jpeg',
                b'\x89PNG\r\n\x1a\n': 'png',
                b'GIF87a': 'gif',
                b'GIF89a': 'gif',
                b'RIFF': 'webp',  # WEBP files start with RIFF
                b'BM': 'bmp'
            }
            
            for header, format_name in image_headers.items():
                if content.startswith(header):
                    return True
            
            return False
            
        except Exception as e:
            logger.error(f"Image validation error: {e}")
            return False

class ParameterValidator:
    """
    SQL injection prevention through parameter validation.
    """
    
    @staticmethod
    def validate_integer(value: Any, min_value: int = None, max_value: int = None) -> Tuple[bool, Optional[int], Optional[str]]:
        """
        Validate and convert integer parameter.
        
        Args:
            value: Value to validate
            min_value: Minimum allowed value
            max_value: Maximum allowed value
            
        Returns:
            Tuple of (is_valid, converted_value, error_message)
        """
        try:
            if isinstance(value, str):
                # Check for injection patterns
                if re.search(r'[^\d\-+]', value):
                    return False, None, "Invalid integer format"
                converted = int(value)
            elif isinstance(value, (int, float)):
                converted = int(value)
            else:
                return False, None, "Invalid integer type"
            
            if min_value is not None and converted < min_value:
                return False, None, f"Value must be at least {min_value}"
            
            if max_value is not None and converted > max_value:
                return False, None, f"Value must be at most {max_value}"
            
            return True, converted, None
            
        except (ValueError, OverflowError):
            return False, None, "Invalid integer format"
    
    @staticmethod
    def validate_string_parameter(value: str, max_length: int = 255, 
                                 pattern: str = None, required: bool = True) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Validate string parameter for database queries.
        
        Args:
            value: String value to validate
            max_length: Maximum allowed length
            pattern: Regex pattern to match
            required: Whether the parameter is required
            
        Returns:
            Tuple of (is_valid, sanitized_value, error_message)
        """
        try:
            if not value and required:
                return False, None, "Parameter is required"
            
            if not value and not required:
                return True, None, None
            
            if len(value) > max_length:
                return False, None, f"Parameter exceeds maximum length of {max_length}"
            
            # Sanitize the string
            sanitizer = InputSanitizer()
            sanitized = sanitizer.sanitize_string(value, max_length=max_length, allow_html=False, strict=True)
            
            # Pattern validation
            if pattern and not re.match(pattern, sanitized):
                return False, None, "Parameter format is invalid"
            
            return True, sanitized, None
            
        except SecurityValidationError as e:
            return False, None, str(e)
        except Exception as e:
            logger.error(f"String parameter validation error: {e}")
            return False, None, "Parameter validation failed"

# Global instances
_input_sanitizer = None
_csrf_protection = None
_file_validator = None

def get_input_sanitizer() -> InputSanitizer:
    """Get global input sanitizer instance"""
    global _input_sanitizer
    if _input_sanitizer is None:
        _input_sanitizer = InputSanitizer()
    return _input_sanitizer

def get_csrf_protection() -> CSRFProtection:
    """Get global CSRF protection instance"""
    global _csrf_protection
    if _csrf_protection is None:
        _csrf_protection = CSRFProtection()
    return _csrf_protection

def get_file_validator() -> FileUploadValidator:
    """Get global file upload validator instance"""
    global _file_validator
    if _file_validator is None:
        _file_validator = FileUploadValidator()
    return _file_validator
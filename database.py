import os
import psycopg2
import psycopg2.extras
from psycopg2 import pool
import logging
from contextlib import contextmanager
from typing import Optional, Dict, Any, List, Tuple

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DatabaseManager:
    """
    Database connection manager with connection pooling for PostgreSQL.
    Handles database connections, transactions, and provides utility functions.
    """
    
    def __init__(self, min_connections: int = 1, max_connections: int = 10):
        """
        Initialize database manager with connection pool.
        
        Args:
            min_connections: Minimum number of connections in pool
            max_connections: Maximum number of connections in pool
        """
        self.database_url = os.getenv("DATABASE_URL")
        if not self.database_url:
            raise ValueError("DATABASE_URL environment variable is required")
        
        try:
            # Create connection pool
            self.connection_pool = psycopg2.pool.ThreadedConnectionPool(
                min_connections,
                max_connections,
                self.database_url,
                cursor_factory=psycopg2.extras.RealDictCursor
            )
            logger.info(f"Database connection pool created successfully with {min_connections}-{max_connections} connections")
        except Exception as e:
            logger.error(f"Failed to create database connection pool: {e}")
            raise
    
    @contextmanager
    def get_connection(self):
        """
        Context manager for database connections.
        Automatically handles connection acquisition and release.
        """
        connection = None
        try:
            connection = self.connection_pool.getconn()
            if connection:
                yield connection
        except Exception as e:
            if connection:
                connection.rollback()
            logger.error(f"Database connection error: {e}")
            raise
        finally:
            if connection:
                self.connection_pool.putconn(connection)
    
    @contextmanager
    def get_cursor(self, commit: bool = True):
        """
        Context manager for database cursors with automatic transaction handling.
        
        Args:
            commit: Whether to commit the transaction automatically
        """
        with self.get_connection() as connection:
            cursor = connection.cursor()
            try:
                yield cursor
                if commit:
                    connection.commit()
            except Exception as e:
                connection.rollback()
                logger.error(f"Database operation failed: {e}")
                raise
            finally:
                cursor.close()
    
    def execute_query(self, query: str, params: Optional[tuple] = None, fetch_one: bool = False, fetch_all: bool = True) -> Optional[Any]:
        """
        Execute a SQL query and return results.
        
        Args:
            query: SQL query string
            params: Query parameters
            fetch_one: Return only one result
            fetch_all: Return all results
            
        Returns:
            Query results or None
        """
        try:
            with self.get_cursor() as cursor:
                cursor.execute(query, params)
                
                if fetch_one:
                    return cursor.fetchone()
                elif fetch_all:
                    return cursor.fetchall()
                else:
                    return None
        except Exception as e:
            logger.error(f"Query execution failed: {e}")
            raise
    
    def execute_insert(self, query: str, params: Optional[tuple] = None, return_id: bool = True) -> Optional[int]:
        """
        Execute an INSERT query and optionally return the inserted ID.
        
        Args:
            query: INSERT SQL query
            params: Query parameters
            return_id: Whether to return the inserted row ID
            
        Returns:
            Inserted row ID if return_id is True
        """
        try:
            with self.get_cursor() as cursor:
                cursor.execute(query, params)
                
                if return_id:
                    cursor.execute("SELECT LASTVAL();")
                    result = cursor.fetchone()
                    return result['lastval'] if result else None
                return None
        except Exception as e:
            logger.error(f"Insert operation failed: {e}")
            raise
    
    def execute_update(self, query: str, params: Optional[tuple] = None) -> int:
        """
        Execute an UPDATE or DELETE query and return affected row count.
        
        Args:
            query: UPDATE/DELETE SQL query
            params: Query parameters
            
        Returns:
            Number of affected rows
        """
        try:
            with self.get_cursor() as cursor:
                cursor.execute(query, params)
                return cursor.rowcount
        except Exception as e:
            logger.error(f"Update operation failed: {e}")
            raise
    
    def test_connection(self) -> bool:
        """
        Test database connectivity.
        
        Returns:
            True if connection is successful, False otherwise
        """
        try:
            with self.get_cursor() as cursor:
                cursor.execute("SELECT 1;")
                result = cursor.fetchone()
                return result is not None
        except Exception as e:
            logger.error(f"Connection test failed: {e}")
            return False
    
    def close_all_connections(self):
        """Close all connections in the pool."""
        try:
            if hasattr(self, 'connection_pool') and self.connection_pool:
                self.connection_pool.closeall()
                logger.info("All database connections closed")
        except Exception as e:
            logger.error(f"Error closing connections: {e}")

# Global database manager instance
_db_manager = None

def get_db_manager() -> DatabaseManager:
    """
    Get global database manager instance (singleton pattern).
    
    Returns:
        DatabaseManager instance
    """
    global _db_manager
    if _db_manager is None:
        _db_manager = DatabaseManager()
    return _db_manager

def init_database():
    """Initialize database connection and verify tables exist."""
    db = get_db_manager()
    
    # Test connection
    if not db.test_connection():
        raise Exception("Failed to connect to database")
    
    # Verify required tables exist
    required_tables = ['users', 'user_sessions', 'subscriptions']
    
    for table in required_tables:
        result = db.execute_query(
            "SELECT EXISTS (SELECT FROM information_schema.tables WHERE table_name = %s);",
            (table,),
            fetch_one=True
        )
        
        if not result or not result['exists']:
            raise Exception(f"Required table '{table}' does not exist in database")
    
    logger.info("Database initialization successful - all required tables exist")
    return db

# Database utility functions
def create_user(email: str, password_hash: str, first_name: Optional[str] = None, last_name: Optional[str] = None, verification_token: Optional[str] = None) -> int:
    """
    Create a new user in the database.
    
    Args:
        email: User's email address
        password_hash: Hashed password
        first_name: User's first name (optional)
        last_name: User's last name (optional)
        verification_token: Email verification token (optional)
        
    Returns:
        User ID of the created user
    """
    db = get_db_manager()
    
    query = """
        INSERT INTO users (email, password_hash, first_name, last_name, verification_token, is_verified)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    
    # Set is_verified based on whether verification is required
    is_verified = verification_token is None
    
    user_id = db.execute_insert(
        query,
        (email, password_hash, first_name, last_name, verification_token, is_verified)
    )
    
    logger.info(f"User created with ID: {user_id}")
    return user_id

def get_user_by_email(email: str) -> Optional[Dict[str, Any]]:
    """
    Get user by email address.
    
    Args:
        email: User's email address
        
    Returns:
        User record as dictionary or None if not found
    """
    db = get_db_manager()
    
    query = "SELECT * FROM users WHERE email = %s"
    result = db.execute_query(query, (email,), fetch_one=True)
    
    return dict(result) if result else None

def get_user_by_id(user_id: int) -> Optional[Dict[str, Any]]:
    """
    Get user by ID.
    
    Args:
        user_id: User's ID
        
    Returns:
        User record as dictionary or None if not found
    """
    db = get_db_manager()
    
    query = "SELECT * FROM users WHERE id = %s"
    result = db.execute_query(query, (user_id,), fetch_one=True)
    
    return dict(result) if result else None

def create_user_session(user_id: int, session_token: str, expires_at) -> int:
    """
    Create a new user session.
    
    Args:
        user_id: User's ID
        session_token: Session token string
        expires_at: Session expiration datetime
        
    Returns:
        Session ID
    """
    db = get_db_manager()
    
    query = """
        INSERT INTO user_sessions (user_id, session_token, expires_at)
        VALUES (%s, %s, %s)
    """
    
    session_id = db.execute_insert(query, (user_id, session_token, expires_at))
    logger.info(f"Session created with ID: {session_id} for user: {user_id}")
    return session_id

def get_session_by_token(session_token: str) -> Optional[Dict[str, Any]]:
    """
    Get session by token.
    
    Args:
        session_token: Session token string
        
    Returns:
        Session record as dictionary or None if not found
    """
    db = get_db_manager()
    
    query = """
        SELECT s.*, u.email, u.first_name, u.last_name, u.is_verified
        FROM user_sessions s
        JOIN users u ON s.user_id = u.id
        WHERE s.session_token = %s AND s.expires_at > NOW()
    """
    
    result = db.execute_query(query, (session_token,), fetch_one=True)
    return dict(result) if result else None

def delete_session(session_token: str) -> bool:
    """
    Delete a user session.
    
    Args:
        session_token: Session token to delete
        
    Returns:
        True if session was deleted, False if not found
    """
    db = get_db_manager()
    
    query = "DELETE FROM user_sessions WHERE session_token = %s"
    affected_rows = db.execute_update(query, (session_token,))
    
    return affected_rows > 0

def update_user_verification(user_id: int, is_verified: bool = True) -> bool:
    """
    Update user verification status.
    
    Args:
        user_id: User's ID
        is_verified: Verification status
        
    Returns:
        True if user was updated, False if not found
    """
    db = get_db_manager()
    
    query = """
        UPDATE users 
        SET is_verified = %s, verification_token = NULL, updated_at = CURRENT_TIMESTAMP
        WHERE id = %s
    """
    
    affected_rows = db.execute_update(query, (is_verified, user_id))
    return affected_rows > 0

def cleanup_expired_sessions():
    """Remove expired sessions from the database."""
    db = get_db_manager()
    
    query = "DELETE FROM user_sessions WHERE expires_at <= NOW()"
    affected_rows = db.execute_update(query)
    
    if affected_rows > 0:
        logger.info(f"Cleaned up {affected_rows} expired sessions")
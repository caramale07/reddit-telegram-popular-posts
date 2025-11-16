"""
Database module for tracking posted Reddit submissions.
Uses SQLite to prevent duplicate posts.
"""
import sqlite3
import logging
import os
from typing import Optional
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class Database:
    """SQLite database manager for tracking posted submissions."""
    
    def __init__(self, db_path: str):
        """
        Initialize database connection.
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path
        self._ensure_directory()
        self._initialize_database()
    
    def _ensure_directory(self) -> None:
        """Ensure the database directory exists."""
        db_dir = os.path.dirname(self.db_path)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir)
            logger.info(f"Created database directory: {db_dir}")
    
    @contextmanager
    def _get_connection(self):
        """Context manager for database connections."""
        conn = sqlite3.connect(self.db_path)
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def _initialize_database(self) -> None:
        """Create the posts table if it doesn't exist."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS posted_submissions (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    subreddit TEXT NOT NULL,
                    url TEXT NOT NULL,
                    upvotes INTEGER NOT NULL,
                    posted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_subreddit 
                ON posted_submissions(subreddit)
            """)
            cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_posted_at 
                ON posted_submissions(posted_at)
            """)
            logger.info(f"Database initialized at {self.db_path}")
    
    def is_posted(self, submission_id: str) -> bool:
        """
        Check if a submission has already been posted.
        
        Args:
            submission_id: Reddit submission ID
        
        Returns:
            True if submission was already posted, False otherwise
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT 1 FROM posted_submissions WHERE id = ?",
                (submission_id,)
            )
            return cursor.fetchone() is not None
    
    def mark_as_posted(
        self,
        submission_id: str,
        title: str,
        subreddit: str,
        url: str,
        upvotes: int
    ) -> None:
        """
        Mark a submission as posted.
        
        Args:
            submission_id: Reddit submission ID
            title: Post title
            subreddit: Subreddit name
            url: Post URL
            upvotes: Number of upvotes
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT OR IGNORE INTO posted_submissions 
                (id, title, subreddit, url, upvotes)
                VALUES (?, ?, ?, ?, ?)
            """, (submission_id, title, subreddit, url, upvotes))
            logger.debug(f"Marked submission {submission_id} as posted")
    
    def get_posted_count(self, subreddit: Optional[str] = None) -> int:
        """
        Get count of posted submissions.
        
        Args:
            subreddit: Optional subreddit name to filter by
        
        Returns:
            Number of posted submissions
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            if subreddit:
                cursor.execute(
                    "SELECT COUNT(*) FROM posted_submissions WHERE subreddit = ?",
                    (subreddit,)
                )
            else:
                cursor.execute("SELECT COUNT(*) FROM posted_submissions")
            result = cursor.fetchone()
            return result[0] if result else 0
    
    def cleanup_old_entries(self, days: int = 30) -> int:
        """
        Remove entries older than specified days.
        
        Args:
            days: Number of days to keep
        
        Returns:
            Number of deleted entries
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                DELETE FROM posted_submissions 
                WHERE posted_at < datetime('now', '-' || ? || ' days')
            """, (days,))
            deleted = cursor.rowcount
            if deleted > 0:
                logger.info(f"Cleaned up {deleted} old entries from database")
            return deleted

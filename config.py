"""
Configuration management for Reddit-Telegram bot.
Loads and validates environment variables.
"""
import os
from typing import List
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Application configuration loaded from environment variables."""
    
    # Reddit API Configuration
    REDDIT_CLIENT_ID: str = os.getenv("REDDIT_CLIENT_ID", "")
    REDDIT_CLIENT_SECRET: str = os.getenv("REDDIT_CLIENT_SECRET", "")
    REDDIT_USER_AGENT: str = os.getenv("REDDIT_USER_AGENT", "reddit-telegram-bot/1.0")
    
    # Telegram Configuration
    TELEGRAM_BOT_TOKEN: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    TELEGRAM_CHAT_ID: str = os.getenv("TELEGRAM_CHAT_ID", "")
    
    # Bot Behavior Configuration
    SUBREDDITS: List[str] = [
        sub.strip() for sub in os.getenv("SUBREDDITS", "python").split(",")
    ]
    POSTS_LIMIT: int = int(os.getenv("POSTS_LIMIT", "10"))
    MIN_UPVOTES: int = int(os.getenv("MIN_UPVOTES", "100"))
    CHECK_INTERVAL: int = int(os.getenv("CHECK_INTERVAL", "3600"))
    
    # Database Configuration
    DATABASE_PATH: str = os.getenv("DATABASE_PATH", "data/posts.db")
    
    # Logging Configuration
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    
    @classmethod
    def validate(cls) -> None:
        """Validate that all required configuration values are set."""
        errors = []
        
        if not cls.REDDIT_CLIENT_ID:
            errors.append("REDDIT_CLIENT_ID is not set")
        
        if not cls.REDDIT_CLIENT_SECRET:
            errors.append("REDDIT_CLIENT_SECRET is not set")
        
        if not cls.TELEGRAM_BOT_TOKEN:
            errors.append("TELEGRAM_BOT_TOKEN is not set")
        
        if not cls.TELEGRAM_CHAT_ID:
            errors.append("TELEGRAM_CHAT_ID is not set")
        
        if not cls.SUBREDDITS:
            errors.append("SUBREDDITS is not set or empty")
        
        if cls.POSTS_LIMIT < 1:
            errors.append("POSTS_LIMIT must be at least 1")
        
        if cls.MIN_UPVOTES < 0:
            errors.append("MIN_UPVOTES must be non-negative")
        
        if cls.CHECK_INTERVAL < 60:
            errors.append("CHECK_INTERVAL must be at least 60 seconds")
        
        if errors:
            error_message = "Configuration validation failed:\n" + "\n".join(f"  - {err}" for err in errors)
            raise ValueError(error_message)
    
    @classmethod
    def display(cls) -> str:
        """Return a safe representation of configuration (without secrets)."""
        return f"""
Configuration:
  Reddit User Agent: {cls.REDDIT_USER_AGENT}
  Subreddits: {', '.join(cls.SUBREDDITS)}
  Posts Limit: {cls.POSTS_LIMIT}
  Min Upvotes: {cls.MIN_UPVOTES}
  Check Interval: {cls.CHECK_INTERVAL}s
  Database Path: {cls.DATABASE_PATH}
  Log Level: {cls.LOG_LEVEL}
"""

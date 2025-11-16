"""
Main service orchestrator for Reddit-Telegram bot.
Coordinates fetching posts from Reddit and sending them to Telegram.
"""
import asyncio
import logging
import os
import sys
import time
from typing import List, Dict, Any

from config import Config
from database import Database
from reddit_fetcher import RedditFetcher
from telegram_sender import TelegramSender


def setup_logging() -> None:
    """Configure logging for the application."""
    # Ensure logs directory exists
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    log_level = getattr(logging, Config.LOG_LEVEL.upper(), logging.INFO)
    
    logging.basicConfig(
        level=log_level,
        format=log_format,
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler("logs/reddit_telegram.log")
        ]
    )


logger = logging.getLogger(__name__)


class RedditTelegramBot:
    """Main bot orchestrator."""
    
    def __init__(self):
        """Initialize the bot with all components."""
        logger.info("Initializing Reddit-Telegram bot...")
        
        # Initialize components
        self.db = Database(Config.DATABASE_PATH)
        self.reddit = RedditFetcher(
            client_id=Config.REDDIT_CLIENT_ID,
            client_secret=Config.REDDIT_CLIENT_SECRET,
            user_agent=Config.REDDIT_USER_AGENT
        )
        self.telegram = TelegramSender(
            bot_token=Config.TELEGRAM_BOT_TOKEN,
            chat_id=Config.TELEGRAM_CHAT_ID
        )
        
        logger.info("Bot initialized successfully")
    
    async def test_connections(self) -> bool:
        """
        Test connections to Reddit and Telegram APIs.
        
        Returns:
            True if both connections are successful, False otherwise
        """
        logger.info("Testing API connections...")
        
        reddit_ok = self.reddit.test_connection()
        telegram_ok = await self.telegram.test_connection()
        
        if reddit_ok and telegram_ok:
            logger.info("All API connections are working")
            return True
        else:
            if not reddit_ok:
                logger.error("Reddit API connection failed")
            if not telegram_ok:
                logger.error("Telegram API connection failed")
            return False
    
    def filter_posts(self, posts: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Filter posts based on criteria and database.
        
        Args:
            posts: List of posts to filter
        
        Returns:
            List of posts that meet criteria and haven't been posted
        """
        filtered = []
        
        for post in posts:
            # Check minimum upvotes threshold
            if post["upvotes"] < Config.MIN_UPVOTES:
                logger.debug(
                    f"Post {post['id']} skipped: upvotes ({post['upvotes']}) "
                    f"below threshold ({Config.MIN_UPVOTES})"
                )
                continue
            
            # Check if already posted
            if self.db.is_posted(post["id"]):
                logger.debug(f"Post {post['id']} skipped: already posted")
                continue
            
            filtered.append(post)
        
        logger.info(f"Filtered {len(filtered)} posts from {len(posts)} total")
        return filtered
    
    async def process_posts(self, posts: List[Dict[str, Any]]) -> int:
        """
        Process and send posts to Telegram.
        
        Args:
            posts: List of posts to process
        
        Returns:
            Number of successfully posted messages
        """
        success_count = 0
        
        for post in posts:
            logger.info(
                f"Processing post: r/{post['subreddit']} - "
                f"{post['title'][:50]}... ({post['upvotes']} upvotes)"
            )
            
            # Send to Telegram
            if await self.telegram.send_post(post):
                # Mark as posted in database
                self.db.mark_as_posted(
                    submission_id=post["id"],
                    title=post["title"],
                    subreddit=post["subreddit"],
                    url=post["url"],
                    upvotes=post["upvotes"]
                )
                success_count += 1
                
                # Small delay to avoid rate limiting
                await asyncio.sleep(1)
            else:
                logger.warning(f"Failed to send post {post['id']} to Telegram")
        
        return success_count
    
    async def run_cycle(self) -> None:
        """Run a single fetch-filter-post cycle."""
        logger.info("=" * 50)
        logger.info("Starting new cycle")
        logger.info("=" * 50)
        
        try:
            # Fetch posts from Reddit
            posts = self.reddit.fetch_from_multiple_subreddits(
                subreddit_names=Config.SUBREDDITS,
                limit=Config.POSTS_LIMIT,
                time_filter="day"
            )
            
            if not posts:
                logger.info("No posts fetched from Reddit")
                return
            
            # Filter posts
            filtered_posts = self.filter_posts(posts)
            
            if not filtered_posts:
                logger.info("No new posts to send after filtering")
                return
            
            # Process and send posts
            sent_count = await self.process_posts(filtered_posts)
            logger.info(f"Successfully sent {sent_count} posts to Telegram")
            
            # Display statistics
            total_posted = self.db.get_posted_count()
            logger.info(f"Total posts in database: {total_posted}")
            
        except Exception as e:
            logger.error(f"Error during cycle execution: {e}", exc_info=True)
    
    async def run(self) -> None:
        """Run the bot in continuous mode."""
        logger.info("Starting Reddit-Telegram bot")
        logger.info(Config.display())
        
        # Test connections first
        if not await self.test_connections():
            logger.error("Connection tests failed. Exiting.")
            sys.exit(1)
        
        logger.info(f"Bot will run every {Config.CHECK_INTERVAL} seconds")
        
        cycle_count = 0
        while True:
            try:
                cycle_count += 1
                logger.info(f"Cycle #{cycle_count}")
                
                await self.run_cycle()
                
                logger.info(f"Cycle complete. Sleeping for {Config.CHECK_INTERVAL} seconds...")
                await asyncio.sleep(Config.CHECK_INTERVAL)
                
            except KeyboardInterrupt:
                logger.info("Received interrupt signal. Shutting down gracefully...")
                break
            except Exception as e:
                logger.error(f"Unexpected error in main loop: {e}", exc_info=True)
                logger.info("Waiting 60 seconds before retrying...")
                await asyncio.sleep(60)
        
        logger.info("Bot stopped")


async def main():
    """Application entry point."""
    # Setup logging first
    setup_logging()
    
    try:
        # Validate configuration
        Config.validate()
        
        # Create and run bot
        bot = RedditTelegramBot()
        await bot.run()
        
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())

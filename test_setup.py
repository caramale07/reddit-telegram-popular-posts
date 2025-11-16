"""
Test script to verify API connections and configuration.
Run this before starting the main bot to ensure everything is set up correctly.
"""
import asyncio
import sys
import logging

# Setup basic logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def print_header(text: str) -> None:
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60 + "\n")


def print_result(test_name: str, success: bool, message: str = "") -> None:
    """Print test result with formatting."""
    status = "✅ PASS" if success else "❌ FAIL"
    print(f"{status} - {test_name}")
    if message:
        print(f"     {message}")


async def test_configuration() -> bool:
    """Test configuration loading and validation."""
    print_header("Testing Configuration")
    
    try:
        from config import Config
        Config.validate()
        print_result("Configuration", True, "All required settings are present")
        print("\nLoaded configuration:")
        print(Config.display())
        return True
    except ValueError as e:
        print_result("Configuration", False, str(e))
        return False
    except Exception as e:
        print_result("Configuration", False, f"Unexpected error: {e}")
        return False


async def test_reddit_connection() -> bool:
    """Test Reddit API connection."""
    print_header("Testing Reddit API Connection")
    
    try:
        from config import Config
        from reddit_fetcher import RedditFetcher
        
        reddit = RedditFetcher(
            client_id=Config.REDDIT_CLIENT_ID,
            client_secret=Config.REDDIT_CLIENT_SECRET,
            user_agent=Config.REDDIT_USER_AGENT
        )
        
        if reddit.test_connection():
            print_result("Reddit API", True, "Connection successful")
            
            # Try to fetch a sample post
            print("\nFetching sample posts from r/python...")
            posts = reddit.fetch_top_posts("python", limit=3, time_filter="day")
            
            if posts:
                print(f"\nFetched {len(posts)} sample posts:")
                for i, post in enumerate(posts, 1):
                    print(f"  {i}. {post['title'][:60]}... ({post['upvotes']} upvotes)")
                return True
            else:
                print_result("Reddit Fetch", False, "Could not fetch posts")
                return False
        else:
            print_result("Reddit API", False, "Connection failed")
            return False
            
    except Exception as e:
        print_result("Reddit API", False, f"Error: {e}")
        return False


async def test_telegram_connection() -> bool:
    """Test Telegram bot connection."""
    print_header("Testing Telegram Bot Connection")
    
    try:
        from config import Config
        from telegram_sender import TelegramSender
        
        telegram = TelegramSender(
            bot_token=Config.TELEGRAM_BOT_TOKEN,
            chat_id=Config.TELEGRAM_CHAT_ID
        )
        
        if await telegram.test_connection():
            print_result("Telegram Bot", True, "Connection successful")
            
            # Ask user if they want to send a test message
            print("\nWould you like to send a test message to your channel? (y/n): ", end="")
            response = input().strip().lower()
            
            if response == 'y':
                print("\nSending test message...")
                test_message = "🤖 *Test Message*\n\nThis is a test message from the Reddit\\-Telegram bot\\.\nIf you see this, your bot is configured correctly\\!"
                
                if await telegram.send_message(test_message):
                    print_result("Test Message", True, "Check your Telegram channel!")
                else:
                    print_result("Test Message", False, "Failed to send test message")
            
            return True
        else:
            print_result("Telegram Bot", False, "Connection failed")
            return False
            
    except Exception as e:
        print_result("Telegram Bot", False, f"Error: {e}")
        return False


async def test_database() -> bool:
    """Test database initialization."""
    print_header("Testing Database")
    
    try:
        from config import Config
        from database import Database
        
        db = Database(Config.DATABASE_PATH)
        count = db.get_posted_count()
        
        print_result("Database", True, f"Database initialized successfully")
        print(f"     Current posted items: {count}")
        return True
        
    except Exception as e:
        print_result("Database", False, f"Error: {e}")
        return False


async def main():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("  Reddit-Telegram Bot - Configuration Test")
    print("=" * 60)
    
    # Run all tests
    config_ok = await test_configuration()
    if not config_ok:
        print("\n⚠️  Configuration test failed. Please check your .env file.")
        print("   See API_SETUP.md for detailed setup instructions.")
        sys.exit(1)
    
    reddit_ok = await test_reddit_connection()
    telegram_ok = await test_telegram_connection()
    database_ok = await test_database()
    
    # Summary
    print_header("Test Summary")
    
    all_passed = config_ok and reddit_ok and telegram_ok and database_ok
    
    if all_passed:
        print("✅ All tests passed! Your bot is ready to run.")
        print("\nTo start the bot, run:")
        print("   python main.py")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        print("\nFor help, see:")
        print("   - API_SETUP.md for API configuration")
        print("   - README.md for general setup")
        print("   - DEPLOYMENT.md for deployment options")
        sys.exit(1)
    
    print()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user.")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        sys.exit(1)

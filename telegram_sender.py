"""
Telegram bot module for sending messages to a channel.
Uses python-telegram-bot library.
"""
import logging
from typing import Dict, Any
from telegram import Bot
from telegram.error import TelegramError
from telegram.constants import ParseMode

logger = logging.getLogger(__name__)


class TelegramSender:
    """Handles sending messages to Telegram channel."""
    
    def __init__(self, bot_token: str, chat_id: str):
        """
        Initialize Telegram bot.
        
        Args:
            bot_token: Telegram bot token from BotFather
            chat_id: Target chat/channel ID
        """
        self.bot = Bot(token=bot_token)
        self.chat_id = chat_id
        logger.info("Telegram bot initialized")
    
    def format_post_message(self, post: Dict[str, Any]) -> str:
        """
        Format a Reddit post into a Telegram message.
        
        Args:
            post: Dictionary containing post information
        
        Returns:
            Formatted message string with Markdown
        """
        title = post["title"]
        subreddit = post["subreddit"]
        upvotes = post["upvotes"]
        num_comments = post["num_comments"]
        url = post["url"]
        author = post["author"]
        
        # Escape special characters for MarkdownV2
        def escape_markdown(text: str) -> str:
            """Escape special characters for Telegram MarkdownV2."""
            special_chars = ['_', '*', '[', ']', '(', ')', '~', '`', '>', '#', '+', '-', '=', '|', '{', '}', '.', '!']
            for char in special_chars:
                text = text.replace(char, f'\\{char}')
            return text
        
        # Create message with MarkdownV2 formatting
        message = f"""
🔥 *Popular Post from r/{escape_markdown(subreddit)}*

*{escape_markdown(title)}*

👤 Posted by: u/{escape_markdown(author)}
⬆️ Upvotes: *{escape_markdown(str(upvotes))}*
💬 Comments: {escape_markdown(str(num_comments))}

[Read on Reddit]({escape_markdown(url)})
"""
        return message.strip()
    
    async def send_message(self, message: str) -> bool:
        """
        Send a message to the configured chat.
        
        Args:
            message: Message text to send
        
        Returns:
            True if message was sent successfully, False otherwise
        """
        try:
            await self.bot.send_message(
                chat_id=self.chat_id,
                text=message,
                parse_mode=ParseMode.MARKDOWN_V2,
                disable_web_page_preview=False
            )
            logger.info("Message sent successfully to Telegram")
            return True
        except TelegramError as e:
            logger.error(f"Failed to send message to Telegram: {e}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error sending message to Telegram: {e}")
            return False
    
    async def send_post(self, post: Dict[str, Any]) -> bool:
        """
        Format and send a Reddit post to Telegram.
        
        Args:
            post: Dictionary containing post information
        
        Returns:
            True if post was sent successfully, False otherwise
        """
        message = self.format_post_message(post)
        return await self.send_message(message)
    
    async def test_connection(self) -> bool:
        """
        Test Telegram bot connection by getting bot info.
        
        Returns:
            True if connection is successful, False otherwise
        """
        try:
            bot_info = await self.bot.get_me()
            logger.info(f"Telegram bot connection test successful. Bot: @{bot_info.username}")
            return True
        except TelegramError as e:
            logger.error(f"Telegram bot connection test failed: {e}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error during Telegram bot connection test: {e}")
            return False

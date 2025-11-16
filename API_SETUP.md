# API Setup Guide

Complete guide to setting up Reddit and Telegram API credentials for the bot.

## Table of Contents

1. [Reddit API Setup](#reddit-api-setup)
2. [Telegram Bot Setup](#telegram-bot-setup)
3. [Configuration](#configuration)
4. [Testing](#testing)

---

## Reddit API Setup

### Step 1: Create a Reddit Account

If you don't have one already, create a Reddit account at https://www.reddit.com

### Step 2: Create an Application

1. Go to https://www.reddit.com/prefs/apps
2. Scroll to the bottom and click **"Create App"** or **"Create Another App"**

### Step 3: Fill in the Application Details

- **Name**: `reddit-telegram-bot` (or any name you prefer)
- **App type**: Select **"script"** (this is for personal use scripts)
- **Description**: `Bot to forward popular Reddit posts to Telegram` (optional)
- **About URL**: Leave blank (optional)
- **Redirect URI**: `http://localhost:8080` (required but not used)
- **Permissions**: Leave as default (read-only)

### Step 4: Submit and Get Credentials

Click **"Create app"** button.

You'll see your app details:

```
reddit-telegram-bot
personal use script by YOUR_USERNAME
[icons for edit/delete]

Secret: xxxxxxxxxxxxxxxxxxxxxxxxxx
```

**Important Credentials:**

- **Client ID**: The string under your app name (looks like: `abc123def456xyz`)
- **Client Secret**: The string next to "Secret:" (looks like: `xxXXxxXXxxXXxxXXxxXXxxXXxx`)

### Step 5: Note Your Credentials

Save these values - you'll need them for the `.env` file:

```
REDDIT_CLIENT_ID=abc123def456xyz
REDDIT_CLIENT_SECRET=xxXXxxXXxxXXxxXXxxXXxxXXxx
REDDIT_USER_AGENT=reddit-telegram-bot/1.0
```

### Visual Guide

```
┌─────────────────────────────────────┐
│ reddit-telegram-bot                 │  ← Your app name
│ personal use script by username     │
│                                     │
│ [Edit] [Delete]                     │
│                                     │
│ abc123def456xyz                     │  ← CLIENT_ID (under app name)
│                                     │
│ Secret: xxXXxxXXxxXXxxXXxxXXxx     │  ← CLIENT_SECRET
└─────────────────────────────────────┘
```

---

## Telegram Bot Setup

### Step 1: Create a Bot with BotFather

1. Open Telegram and search for **@BotFather** (official Telegram bot)
2. Start a chat with BotFather
3. Send the command: `/newbot`
4. Follow the prompts:
   - **Bot name**: `Reddit Popular Posts` (can be anything)
   - **Bot username**: `reddit_posts_bot` (must end with 'bot' and be unique)

### Step 2: Get Your Bot Token

BotFather will respond with:

```
Done! Congratulations on your new bot. You will find it at t.me/reddit_posts_bot.

Use this token to access the HTTP API:
1234567890:ABCdefGHIjklMNOpqrsTUVwxyz123456789

For a description of the Bot API, see this page: https://core.telegram.org/bots/api
```

**Save the token** - this is your `TELEGRAM_BOT_TOKEN`.

### Step 3: Create or Choose a Channel

You can either:

**Option A: Create a new channel**

1. In Telegram, tap the menu (☰) and select "New Channel"
2. Give it a name (e.g., "Reddit Popular Posts")
3. Choose "Public" or "Private"
4. If public, set a username (e.g., `@reddit_popular_posts`)
5. Create the channel

**Option B: Use an existing channel**

- Make sure you're an admin of the channel

### Step 4: Add Bot to Channel

1. Go to your channel
2. Tap the channel name at the top
3. Tap "Administrators"
4. Tap "Add Administrator"
5. Search for your bot username (e.g., `@reddit_posts_bot`)
6. Add the bot and grant it "Post Messages" permission
7. Save

### Step 5: Get Your Chat ID

There are several ways to get your channel's chat ID:

#### Method 1: Public Channel (Easiest)

If your channel is public with a username:

```
TELEGRAM_CHAT_ID=@your_channel_username
```

For example: `@reddit_popular_posts`

#### Method 2: Using @userinfobot

1. Forward a message from your channel to [@userinfobot](https://t.me/userinfobot)
2. It will reply with the channel ID (format: `-100XXXXXXXXXX`)

#### Method 3: Using getUpdates API

1. Send a test message to your channel
2. Visit this URL in your browser (replace `YOUR_BOT_TOKEN`):

```
https://api.telegram.org/botYOUR_BOT_TOKEN/getUpdates
```

3. Look for `"chat":{"id":-100XXXXXXXXXX}` in the JSON response
4. Use this numeric ID

### Step 6: Test Your Bot

Send a test message to verify the bot can post:

```bash
curl -X POST "https://api.telegram.org/botYOUR_BOT_TOKEN/sendMessage" \
     -d "chat_id=@your_channel_username" \
     -d "text=Test message from bot"
```

### Example Telegram Configuration

```
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz123456789
TELEGRAM_CHAT_ID=@reddit_popular_posts
```

Or with numeric ID:

```
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz123456789
TELEGRAM_CHAT_ID=-1001234567890
```

---

## Configuration

### Complete .env File

Create a `.env` file in the project root with all your credentials:

```env
# Reddit API Credentials
REDDIT_CLIENT_ID=abc123def456xyz
REDDIT_CLIENT_SECRET=xxXXxxXXxxXXxxXXxxXXxxXXxx
REDDIT_USER_AGENT=reddit-telegram-bot/1.0

# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz123456789
TELEGRAM_CHAT_ID=@reddit_popular_posts

# Subreddits to monitor (comma-separated)
SUBREDDITS=python,programming,technology

# How many top posts to fetch per subreddit
POSTS_LIMIT=10

# Minimum upvotes threshold for a post to be forwarded
MIN_UPVOTES=100

# Check interval in seconds (3600 = 1 hour)
CHECK_INTERVAL=3600

# Database file path
DATABASE_PATH=data/posts.db

# Log level
LOG_LEVEL=INFO
```

### Configuration Options Explained

| Variable               | Description                 | Example         | Required           |
| ---------------------- | --------------------------- | --------------- | ------------------ |
| `REDDIT_CLIENT_ID`     | Your Reddit app's client ID | `abc123def456`  | Yes                |
| `REDDIT_CLIENT_SECRET` | Your Reddit app's secret    | `xxXXxxXXxx`    | Yes                |
| `REDDIT_USER_AGENT`    | Identifier for your bot     | `mybot/1.0`     | Yes                |
| `TELEGRAM_BOT_TOKEN`   | Token from BotFather        | `123:ABC-DEF`   | Yes                |
| `TELEGRAM_CHAT_ID`     | Channel username or ID      | `@mychannel`    | Yes                |
| `SUBREDDITS`           | Comma-separated list        | `python,linux`  | Yes                |
| `POSTS_LIMIT`          | Posts per subreddit         | `10`            | No (default: 10)   |
| `MIN_UPVOTES`          | Minimum score threshold     | `100`           | No (default: 100)  |
| `CHECK_INTERVAL`       | Seconds between checks      | `3600`          | No (default: 3600) |
| `DATABASE_PATH`        | SQLite database path        | `data/posts.db` | No                 |
| `LOG_LEVEL`            | Logging verbosity           | `INFO`          | No                 |

---

## Testing

### Test Configuration

Before running the bot, validate your configuration:

```bash
python -c "from config import Config; Config.validate(); print('✅ Configuration is valid')"
```

### Test Reddit Connection

```python
from config import Config
from reddit_fetcher import RedditFetcher

reddit = RedditFetcher(
    Config.REDDIT_CLIENT_ID,
    Config.REDDIT_CLIENT_SECRET,
    Config.REDDIT_USER_AGENT
)

if reddit.test_connection():
    print("✅ Reddit API connection successful")
else:
    print("❌ Reddit API connection failed")
```

### Test Telegram Connection

```python
import asyncio
from config import Config
from telegram_sender import TelegramSender

async def test():
    telegram = TelegramSender(
        Config.TELEGRAM_BOT_TOKEN,
        Config.TELEGRAM_CHAT_ID
    )

    if await telegram.test_connection():
        print("✅ Telegram bot connection successful")
    else:
        print("❌ Telegram bot connection failed")

asyncio.run(test())
```

### Test Full Flow

```bash
# Dry run - check what would be posted
python main.py
```

Watch the logs to see if posts are fetched and filtered correctly.

---

## Troubleshooting

### Reddit API Issues

**Error: 401 Unauthorized**

- Double-check your `REDDIT_CLIENT_ID` and `REDDIT_CLIENT_SECRET`
- Make sure there are no extra spaces or quotes
- Verify the app type is set to "script"

**Error: 429 Too Many Requests**

- Reddit is rate limiting you
- Increase `CHECK_INTERVAL` to at least 3600 (1 hour)
- Make sure only one instance is running

**Error: 403 Forbidden**

- Check if your Reddit account is shadowbanned
- Verify your app is still active at https://www.reddit.com/prefs/apps

### Telegram API Issues

**Error: 400 Bad Request**

- Invalid `TELEGRAM_CHAT_ID` format
- Try both `@username` and numeric ID formats
- Make sure there are no extra characters

**Error: 401 Unauthorized**

- Invalid `TELEGRAM_BOT_TOKEN`
- Verify the token with BotFather using `/mybot`
- Create a new token if needed: `/token`

**Error: 403 Forbidden**

- Bot is not an admin in the channel
- Bot was removed from the channel
- Check bot permissions (needs "Post Messages")

**Error: 400 Chat not found**

- For private channels, use numeric ID (starts with `-100`)
- For public channels, ensure username is correct with `@`
- Forward a message from the channel to @userinfobot to get the ID

---

## Security Notes

⚠️ **Important Security Practices:**

1. **Never commit `.env` file** to version control
2. **Keep your bot token secret** - anyone with it can control your bot
3. **Rotate credentials** if you suspect they've been compromised
4. **Use environment variables** in production, not hardcoded values
5. **Limit bot permissions** to only what's needed (just "Post Messages")
6. **Monitor bot activity** through logs
7. **Use a dedicated Reddit account** for the bot (optional but recommended)

### Rotating Credentials

**Reddit:**

1. Go to https://www.reddit.com/prefs/apps
2. Click "Edit" on your app
3. Click "Generate new secret"
4. Update your `.env` file

**Telegram:**

1. Message @BotFather
2. Send `/mybots`
3. Select your bot
4. Choose "API Token" → "Revoke current token"
5. Update your `.env` file

---

## Support

If you're still having issues:

1. Check the logs: `tail -f logs/reddit_telegram.log`
2. Enable debug logging: Set `LOG_LEVEL=DEBUG` in `.env`
3. Test individual components using the test scripts above
4. Review the [README.md](README.md) for common issues
5. Check Reddit API documentation: https://www.reddit.com/dev/api
6. Check Telegram Bot API documentation: https://core.telegram.org/bots/api

---

## Quick Reference

### Reddit App URL

https://www.reddit.com/prefs/apps

### Telegram BotFather

@BotFather on Telegram

### Get Telegram Chat ID

@userinfobot on Telegram

### Test Bot Token

```
https://api.telegram.org/botYOUR_TOKEN/getMe
```

### Test Send Message

```
https://api.telegram.org/botYOUR_TOKEN/sendMessage?chat_id=@channel&text=test
```

# Reddit to Telegram Popular Posts

A production-ready Python service that periodically fetches popular posts from specific subreddits and forwards them to a Telegram channel.

## Features

- 📖 **Read-only**: No posting, commenting, or voting on Reddit
- ⚙️ **Config-driven**: All settings managed via environment variables
- 🔄 **Duplicate prevention**: SQLite database tracks already-posted content
- 🐳 **Docker support**: Easy deployment with Docker and docker-compose
- 📊 **Configurable thresholds**: Set minimum upvotes and fetch limits
- 🔒 **Production-ready**: Proper error handling and logging

## Prerequisites

### Reddit API Setup

1. Go to https://www.reddit.com/prefs/apps
2. Click "Create App" or "Create Another App"
3. Choose "script" as the app type
4. Fill in the details (name, description, redirect URI can be http://localhost:8080)
5. Note down the **client ID** (under the app name) and **client secret**

### Telegram Bot Setup

1. Message [@BotFather](https://t.me/botfather) on Telegram
2. Send `/newbot` and follow the instructions to create a new bot
3. Note down the **bot token**
4. Add your bot to the target channel and make it an admin
5. Get your **chat ID**:
   - For channels: Use format `@channel_username` or `-100XXXXXXXXXX`
   - To find numeric ID: Forward a message from the channel to [@userinfobot](https://t.me/userinfobot)

## Installation

### Option 1: Local Setup

1. Clone the repository:

```bash
git clone https://github.com/caramale07/reddit-telegram-popular-posts.git
cd reddit-telegram-popular-posts
```

2. Create a virtual environment:

```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On Linux/Mac:
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Copy the example environment file and configure it:

```bash
cp .env.example .env
```

5. Edit `.env` with your credentials and preferences

6. Run the service:

```bash
python main.py
```

### Option 2: Docker

1. Clone the repository:

```bash
git clone https://github.com/caramale07/reddit-telegram-popular-posts.git
cd reddit-telegram-popular-posts
```

2. Copy and configure the environment file:

```bash
cp .env.example .env
# Edit .env with your credentials
```

3. Run with docker-compose:

```bash
docker-compose up -d
```

4. View logs:

```bash
docker-compose logs -f
```

5. Stop the service:

```bash
docker-compose down
```

## Configuration

All configuration is done via environment variables in the `.env` file:

| Variable               | Description                            | Example                                     |
| ---------------------- | -------------------------------------- | ------------------------------------------- |
| `REDDIT_CLIENT_ID`     | Reddit app client ID                   | `abc123def456`                              |
| `REDDIT_CLIENT_SECRET` | Reddit app client secret               | `xyz789uvw012`                              |
| `REDDIT_USER_AGENT`    | User agent string                      | `reddit-telegram-bot/1.0`                   |
| `TELEGRAM_BOT_TOKEN`   | Telegram bot token                     | `123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11` |
| `TELEGRAM_CHAT_ID`     | Target channel/chat ID                 | `@mychannel` or `-1001234567890`            |
| `SUBREDDITS`           | Comma-separated subreddit names        | `python,programming,technology`             |
| `POSTS_LIMIT`          | Number of posts to fetch per subreddit | `10`                                        |
| `MIN_UPVOTES`          | Minimum upvotes to forward a post      | `100`                                       |
| `CHECK_INTERVAL`       | Seconds between checks                 | `3600` (1 hour)                             |
| `DATABASE_PATH`        | SQLite database file path              | `data/posts.db`                             |
| `LOG_LEVEL`            | Logging level                          | `INFO`                                      |

## Project Structure

```
reddit-telegram-popular-posts/
├── main.py                 # Main service orchestrator
├── config.py              # Configuration management
├── reddit_fetcher.py      # Reddit API integration
├── telegram_sender.py     # Telegram bot integration
├── database.py            # SQLite database handler
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker image definition
├── docker-compose.yml    # Docker compose configuration
├── .env.example          # Example environment variables
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## How It Works

1. **Initialization**: Loads configuration from environment variables
2. **Reddit Fetch**: Connects to Reddit API and fetches top posts from configured subreddits
3. **Filter**: Applies minimum upvote threshold and checks against database for duplicates
4. **Format**: Creates formatted messages with post title, subreddit, upvotes, and link
5. **Send**: Forwards messages to the configured Telegram channel
6. **Track**: Saves posted items to SQLite database to prevent duplicates
7. **Wait**: Sleeps for the configured interval before repeating

## Deployment

### VPS Deployment

1. SSH into your server
2. Install Docker and docker-compose
3. Clone the repository
4. Configure `.env`
5. Run `docker-compose up -d`
6. Set up log rotation for `logs/` directory

### Monitoring

Check service health:

```bash
# With Docker
docker-compose ps
docker-compose logs -f

# Without Docker
ps aux | grep main.py
tail -f logs/reddit_telegram.log
```

## Troubleshooting

### Reddit API Issues

- **401 Unauthorized**: Check your client ID and secret
- **429 Too Many Requests**: Reddit rate limit reached, increase `CHECK_INTERVAL`

### Telegram Issues

- **400 Bad Request**: Invalid chat ID or bot token
- **403 Forbidden**: Bot is not admin in the channel or was removed

### Database Issues

- **Database locked**: Only one instance should run at a time
- **Corrupted database**: Delete `data/posts.db` and restart (will repost old items once)

## Security Notes

- Never commit `.env` file to version control
- Keep your bot token and API credentials secure
- Use environment variables or secrets management in production
- Regularly rotate API credentials
- Review bot permissions (should only need "Send Messages")

## License

MIT License - Feel free to use and modify as needed.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

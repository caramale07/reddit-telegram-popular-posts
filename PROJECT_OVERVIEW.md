# Project Overview: Reddit-Telegram Popular Posts

## 🎯 Project Purpose

A production-ready Python service that automatically fetches popular posts from specified subreddits and forwards them to a Telegram channel. The bot is read-only, config-driven, and designed for easy deployment on various platforms.

## ✨ Key Features

### Core Functionality

- ✅ **Read-only Reddit access** - No posting, commenting, or voting
- ✅ **Automated posting** - Periodically checks and forwards popular posts
- ✅ **Duplicate prevention** - SQLite database tracks already-posted items
- ✅ **Configurable filters** - Set minimum upvotes and post limits
- ✅ **Multi-subreddit support** - Monitor multiple subreddits simultaneously

### Technical Features

- ✅ **Config-driven** - All settings via environment variables (no secrets in code)
- ✅ **Robust error handling** - Graceful handling of API errors and rate limits
- ✅ **Comprehensive logging** - File and console logging with configurable levels
- ✅ **Docker support** - Easy containerized deployment
- ✅ **Multiple deployment options** - Local, VPS, Docker, or cloud platforms

## 📁 Project Structure

```
reddit-telegram-popular-posts/
│
├── Core Application Files
│   ├── main.py                 # Main orchestrator (entry point)
│   ├── config.py              # Configuration management
│   ├── reddit_fetcher.py      # Reddit API integration (PRAW)
│   ├── telegram_sender.py     # Telegram bot integration
│   └── database.py            # SQLite database handler
│
├── Configuration Files
│   ├── .env.example           # Environment variables template
│   ├── requirements.txt       # Python dependencies
│   └── .gitignore            # Git ignore rules
│
├── Docker Files
│   ├── Dockerfile            # Docker image definition
│   └── docker-compose.yml    # Docker compose configuration
│
├── Deployment Files
│   ├── setup.sh              # Linux/Mac setup script
│   ├── setup.bat             # Windows setup script
│   └── reddit-telegram-bot.service  # Systemd service file
│
├── Testing & Utilities
│   └── test_setup.py         # Setup verification script
│
├── Documentation
│   ├── README.md             # Main project documentation
│   ├── API_SETUP.md          # Detailed API setup guide
│   ├── DEPLOYMENT.md         # Deployment instructions
│   ├── CONTRIBUTING.md       # Contribution guidelines
│   ├── CHANGELOG.md          # Version history
│   └── LICENSE               # MIT License
│
├── CI/CD
│   └── .github/
│       └── workflows/
│           └── ci.yml        # GitHub Actions workflow
│
└── Data Directories
    ├── data/                 # SQLite database storage
    └── logs/                 # Application logs
```

## 🔧 Technology Stack

### Core Dependencies

- **Python 3.8+** - Programming language
- **PRAW 7.7.1** - Python Reddit API Wrapper
- **python-telegram-bot 20.7** - Telegram Bot API wrapper
- **python-dotenv 1.0.0** - Environment variable management
- **SQLite3** - Built-in database (no external DB needed)

### Deployment Options

- **Docker & Docker Compose** - Containerization
- **Systemd** - Linux service management
- **GitHub Actions** - CI/CD pipeline

## 🚀 Quick Start Guide

### 1. Prerequisites

- Python 3.8 or higher
- Reddit API credentials ([guide](API_SETUP.md#reddit-api-setup))
- Telegram bot token ([guide](API_SETUP.md#telegram-bot-setup))

### 2. Installation

**Option A: Automated Setup (Recommended)**

Windows:

```cmd
setup.bat
```

Linux/Mac:

```bash
chmod +x setup.sh
./setup.sh
```

**Option B: Manual Setup**

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate.bat

# Install dependencies
pip install -r requirements.txt

# Configure
cp .env.example .env
# Edit .env with your credentials
```

### 3. Configuration

Edit `.env` file with your credentials:

```env
REDDIT_CLIENT_ID=your_client_id
REDDIT_CLIENT_SECRET=your_client_secret
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=@your_channel
SUBREDDITS=python,programming,technology
MIN_UPVOTES=100
CHECK_INTERVAL=3600
```

### 4. Test Setup

```bash
python test_setup.py
```

### 5. Run the Bot

```bash
python main.py
```

### 6. Docker Deployment (Alternative)

```bash
docker-compose up -d
```

## 📊 How It Works

```
┌─────────────────────────────────────────────────────────────┐
│                     Workflow Overview                        │
└─────────────────────────────────────────────────────────────┘

1. INITIALIZE
   ├── Load configuration from .env
   ├── Connect to Reddit API
   ├── Connect to Telegram Bot API
   └── Initialize SQLite database

2. FETCH POSTS (Every CHECK_INTERVAL seconds)
   ├── Query each configured subreddit
   ├── Get top posts from last 24 hours
   └── Collect up to POSTS_LIMIT posts per subreddit

3. FILTER POSTS
   ├── Check minimum upvote threshold (MIN_UPVOTES)
   ├── Check database for duplicates
   └── Sort by popularity

4. FORMAT & SEND
   ├── Format post as Markdown message
   ├── Send to Telegram channel
   ├── Mark as posted in database
   └── Add small delay to avoid rate limiting

5. WAIT & REPEAT
   └── Sleep for CHECK_INTERVAL seconds
```

## 🔑 Configuration Options

| Variable               | Description              | Default                   | Required |
| ---------------------- | ------------------------ | ------------------------- | -------- |
| `REDDIT_CLIENT_ID`     | Reddit app client ID     | -                         | Yes      |
| `REDDIT_CLIENT_SECRET` | Reddit app secret        | -                         | Yes      |
| `REDDIT_USER_AGENT`    | User agent string        | `reddit-telegram-bot/1.0` | Yes      |
| `TELEGRAM_BOT_TOKEN`   | Bot token from BotFather | -                         | Yes      |
| `TELEGRAM_CHAT_ID`     | Target channel ID        | -                         | Yes      |
| `SUBREDDITS`           | Comma-separated list     | `python`                  | Yes      |
| `POSTS_LIMIT`          | Posts per subreddit      | `10`                      | No       |
| `MIN_UPVOTES`          | Minimum upvote threshold | `100`                     | No       |
| `CHECK_INTERVAL`       | Seconds between checks   | `3600`                    | No       |
| `DATABASE_PATH`        | SQLite DB path           | `data/posts.db`           | No       |
| `LOG_LEVEL`            | Logging verbosity        | `INFO`                    | No       |

## 🚢 Deployment Options

### Local Development

- Perfect for testing and development
- See [README.md](README.md#local-setup)

### Docker

- Recommended for production
- Isolated environment
- Easy updates
- See [DEPLOYMENT.md](DEPLOYMENT.md#docker-deployment)

### VPS (Systemd)

- Traditional server deployment
- Runs as a system service
- Auto-restart on failure
- See [DEPLOYMENT.md](DEPLOYMENT.md#vps-deployment-systemd)

### Cloud Platforms

- AWS EC2, Google Cloud Run, Heroku, etc.
- Scalable and managed
- See [DEPLOYMENT.md](DEPLOYMENT.md#cloud-deployment)

## 📝 Message Format

Posts are sent to Telegram in this format:

```
🔥 Popular Post from r/python

Building a Reddit-Telegram Bot with Python

👤 Posted by: u/developer123
⬆️ Upvotes: 1,234
💬 Comments: 56

[Read on Reddit](https://reddit.com/r/python/...)
```

## 🛡️ Security Best Practices

✅ **No secrets in code** - All credentials via environment variables  
✅ **Read-only Reddit access** - Can't modify anything on Reddit  
✅ **Limited bot permissions** - Only needs "Send Messages" on Telegram  
✅ **.env excluded** - Never committed to version control  
✅ **Minimal dependencies** - Reduces attack surface  
✅ **Regular updates** - Keep dependencies current

## 🔍 Monitoring & Maintenance

### Check Status

```bash
# Local
ps aux | grep main.py

# Docker
docker-compose ps

# Systemd
sudo systemctl status reddit-telegram-bot
```

### View Logs

```bash
# Local
tail -f logs/reddit_telegram.log

# Docker
docker-compose logs -f

# Systemd
sudo journalctl -u reddit-telegram-bot -f
```

### Database Stats

```python
from database import Database
from config import Config

db = Database(Config.DATABASE_PATH)
print(f"Total posted: {db.get_posted_count()}")
```

## 🐛 Troubleshooting

### Common Issues

**Bot not starting**

- Check `.env` file exists and has correct values
- Run `python test_setup.py` to diagnose
- Check logs for specific error messages

**No posts being sent**

- Verify `MIN_UPVOTES` threshold isn't too high
- Check if posts are already in database
- Ensure subreddits have recent popular posts

**API errors**

- **401**: Invalid credentials
- **403**: Bot not admin in Telegram channel
- **429**: Rate limited, increase `CHECK_INTERVAL`

See [README.md](README.md#troubleshooting) for detailed troubleshooting.

## 📚 Documentation Index

- **[README.md](README.md)** - Main documentation, features, quick start
- **[API_SETUP.md](API_SETUP.md)** - Step-by-step API credential setup
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Detailed deployment guides for all platforms
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - Guidelines for contributing to the project
- **[CHANGELOG.md](CHANGELOG.md)** - Version history and changes

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for:

- Development setup
- Coding standards
- Submission process
- Areas needing contribution

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file.

## 🎯 Project Goals

### Achieved ✅

- Read-only Reddit access
- Config-driven architecture
- Duplicate prevention
- Docker support
- Comprehensive documentation
- Multiple deployment options
- Production-ready error handling

### Future Enhancements 🚀

- Unit and integration tests
- Web dashboard for monitoring
- Support for multiple Telegram channels
- Post filtering by flair/keywords
- Prometheus metrics
- Admin commands via Telegram

## 📊 Project Statistics

- **Language**: Python
- **Lines of Code**: ~1,500
- **Dependencies**: 4 core packages
- **Documentation**: 6 comprehensive guides
- **Deployment Options**: 4+ platforms
- **Python Versions**: 3.8 - 3.12

## 🌟 Why This Project?

This project demonstrates:

- **Production-ready code** - Error handling, logging, configuration management
- **Clean architecture** - Modular design with separation of concerns
- **DevOps best practices** - Docker, CI/CD, deployment automation
- **Comprehensive documentation** - Easy for others to use and contribute
- **Security-first** - No secrets in code, minimal permissions

Perfect for:

- Learning Python backend development
- Understanding API integrations
- Practicing DevOps skills
- Building automated content curation tools
- Portfolio project for developers

## 📞 Support

For issues, questions, or suggestions:

1. Check the [documentation](README.md)
2. Search [existing issues](https://github.com/caramale07/reddit-telegram-popular-posts/issues)
3. Open a new issue with details

---

**Built with ❤️ for the Reddit and Telegram communities**

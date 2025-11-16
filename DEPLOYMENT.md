# Deployment Guide

This guide covers different deployment options for the Reddit-Telegram bot.

## Table of Contents

1. [Local Development](#local-development)
2. [Docker Deployment](#docker-deployment)
3. [VPS Deployment (Systemd)](#vps-deployment-systemd)
4. [Cloud Deployment](#cloud-deployment)

---

## Local Development

### Quick Start

**Linux/Mac:**

```bash
chmod +x setup.sh
./setup.sh
source venv/bin/activate
python main.py
```

**Windows:**

```cmd
setup.bat
venv\Scripts\activate.bat
python main.py
```

### Manual Setup

1. Create virtual environment:

```bash
python -m venv venv
```

2. Activate it:

```bash
# Linux/Mac
source venv/bin/activate

# Windows
venv\Scripts\activate.bat
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure environment:

```bash
cp .env.example .env
# Edit .env with your credentials
```

5. Run the bot:

```bash
python main.py
```

---

## Docker Deployment

### Using Docker Compose (Recommended)

1. Clone and configure:

```bash
git clone https://github.com/caramale07/reddit-telegram-popular-posts.git
cd reddit-telegram-popular-posts
cp .env.example .env
# Edit .env with your credentials
```

2. Start the service:

```bash
docker-compose up -d
```

3. View logs:

```bash
docker-compose logs -f
```

4. Stop the service:

```bash
docker-compose down
```

### Using Docker directly

1. Build the image:

```bash
docker build -t reddit-telegram-bot .
```

2. Run the container:

```bash
docker run -d \
  --name reddit-telegram-bot \
  --restart unless-stopped \
  --env-file .env \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/logs:/app/logs \
  reddit-telegram-bot
```

3. View logs:

```bash
docker logs -f reddit-telegram-bot
```

---

## VPS Deployment (Systemd)

This is ideal for running on a Linux VPS (DigitalOcean, Linode, AWS EC2, etc.).

### Prerequisites

- Ubuntu/Debian Linux server
- Python 3.8+ installed
- Sudo access

### Setup Steps

1. **Install Python and dependencies:**

```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv git
```

2. **Clone the repository:**

```bash
cd /opt
sudo git clone https://github.com/caramale07/reddit-telegram-popular-posts.git
cd reddit-telegram-popular-posts
```

3. **Set up permissions:**

```bash
sudo chown -R $USER:$USER /opt/reddit-telegram-popular-posts
```

4. **Create virtual environment and install:**

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
deactivate
```

5. **Configure environment:**

```bash
cp .env.example .env
nano .env  # Edit with your credentials
```

6. **Create systemd service:**

```bash
sudo cp reddit-telegram-bot.service /etc/systemd/system/
sudo nano /etc/systemd/system/reddit-telegram-bot.service
```

Edit the service file and replace:

- `YOUR_USERNAME` with your actual username
- `/path/to/reddit-telegram-popular-posts` with actual path (e.g., `/opt/reddit-telegram-popular-posts`)

7. **Start the service:**

```bash
sudo systemctl daemon-reload
sudo systemctl enable reddit-telegram-bot
sudo systemctl start reddit-telegram-bot
```

8. **Check status:**

```bash
sudo systemctl status reddit-telegram-bot
```

9. **View logs:**

```bash
sudo journalctl -u reddit-telegram-bot -f
# OR
tail -f /opt/reddit-telegram-popular-posts/logs/reddit_telegram.log
```

### Systemd Commands

```bash
# Start the service
sudo systemctl start reddit-telegram-bot

# Stop the service
sudo systemctl stop reddit-telegram-bot

# Restart the service
sudo systemctl restart reddit-telegram-bot

# Check status
sudo systemctl status reddit-telegram-bot

# View logs
sudo journalctl -u reddit-telegram-bot -f

# Disable autostart
sudo systemctl disable reddit-telegram-bot

# Enable autostart
sudo systemctl enable reddit-telegram-bot
```

---

## Cloud Deployment

### AWS EC2

1. Launch an Ubuntu EC2 instance (t2.micro is sufficient)
2. Connect via SSH
3. Follow [VPS Deployment](#vps-deployment-systemd) steps

### DigitalOcean Droplet

1. Create a $5/month Ubuntu droplet
2. Connect via SSH
3. Follow [VPS Deployment](#vps-deployment-systemd) steps

### Google Cloud Run (Docker)

1. Build and push image:

```bash
gcloud builds submit --tag gcr.io/YOUR_PROJECT/reddit-telegram-bot
```

2. Deploy:

```bash
gcloud run deploy reddit-telegram-bot \
  --image gcr.io/YOUR_PROJECT/reddit-telegram-bot \
  --platform managed \
  --region us-central1 \
  --set-env-vars-file .env
```

### Heroku

1. Create `Procfile`:

```
worker: python main.py
```

2. Deploy:

```bash
heroku create your-app-name
heroku config:set $(cat .env | xargs)
git push heroku main
heroku ps:scale worker=1
```

---

## Monitoring & Maintenance

### Log Rotation

For VPS deployments, set up log rotation:

```bash
sudo nano /etc/logrotate.d/reddit-telegram-bot
```

Add:

```
/opt/reddit-telegram-popular-posts/logs/*.log {
    daily
    missingok
    rotate 7
    compress
    delaycompress
    notifempty
    create 0644 username username
}
```

### Database Maintenance

The bot automatically manages the database, but you can manually clean old entries:

```python
from database import Database
from config import Config

db = Database(Config.DATABASE_PATH)
deleted = db.cleanup_old_entries(days=30)
print(f"Cleaned up {deleted} old entries")
```

### Monitoring Script

Create a simple monitoring script:

```bash
#!/bin/bash
# check_bot.sh

if ! pgrep -f "python main.py" > /dev/null; then
    echo "Bot is not running! Restarting..."
    cd /opt/reddit-telegram-popular-posts
    sudo systemctl restart reddit-telegram-bot
fi
```

Add to crontab:

```bash
*/5 * * * * /path/to/check_bot.sh
```

---

## Troubleshooting

### Bot not starting

1. Check logs:

```bash
tail -f logs/reddit_telegram.log
```

2. Verify configuration:

```bash
python -c "from config import Config; Config.validate()"
```

3. Test connections manually:

```python
python
>>> from reddit_fetcher import RedditFetcher
>>> from config import Config
>>> reddit = RedditFetcher(Config.REDDIT_CLIENT_ID, Config.REDDIT_CLIENT_SECRET, Config.REDDIT_USER_AGENT)
>>> reddit.test_connection()
```

### High memory usage

Reduce `POSTS_LIMIT` and `CHECK_INTERVAL` in `.env`

### Rate limiting

Increase `CHECK_INTERVAL` to at least 3600 (1 hour)

---

## Security Best Practices

1. **Never commit .env file**
2. **Use environment-specific configs** for different deployments
3. **Rotate API keys** regularly
4. **Use firewall rules** to restrict access to VPS
5. **Keep dependencies updated**: `pip install -U -r requirements.txt`
6. **Monitor logs** for suspicious activity
7. **Use non-root user** for running the service

---

## Backup & Recovery

### Backup Database

```bash
cp data/posts.db data/posts.db.backup.$(date +%Y%m%d)
```

### Restore Database

```bash
cp data/posts.db.backup.20250116 data/posts.db
sudo systemctl restart reddit-telegram-bot
```

### Automated Backup

Add to crontab:

```bash
0 2 * * * cp /opt/reddit-telegram-popular-posts/data/posts.db /opt/reddit-telegram-popular-posts/data/posts.db.backup.$(date +\%Y\%m\%d)
```

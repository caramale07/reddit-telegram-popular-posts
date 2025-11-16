# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Initial project setup
- Reddit API integration using PRAW
- Telegram bot integration using python-telegram-bot
- SQLite database for tracking posted submissions
- Docker and docker-compose support
- Configuration via environment variables
- Comprehensive documentation (README, API_SETUP, DEPLOYMENT, CONTRIBUTING)
- Setup scripts for Windows and Linux/Mac
- Systemd service file for VPS deployment
- GitHub Actions CI/CD workflow
- Test script for validating setup
- Logging with file and console output
- Duplicate post prevention
- Configurable upvote threshold
- Configurable check interval
- Support for multiple subreddits

### Features

- 📖 Read-only Reddit access (no posting, commenting, or voting)
- ⚙️ Config-driven with no secrets in code
- 🔄 Automatic duplicate prevention via SQLite
- 🐳 Docker support for easy deployment
- 📊 Configurable thresholds and filters
- 🔒 Production-ready with proper error handling and logging
- 🚀 Easy deployment to VPS, Docker, or cloud platforms

## [1.0.0] - 2025-11-16

### Added

- Initial release of Reddit-Telegram Popular Posts bot

---

## Version History

- **1.0.0** (2025-11-16): Initial release

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for information on how to contribute to this project.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

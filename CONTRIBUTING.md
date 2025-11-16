# Contributing to Reddit-Telegram Popular Posts

Thank you for considering contributing to this project! This guide will help you get started.

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [How Can I Contribute?](#how-can-i-contribute)
3. [Development Setup](#development-setup)
4. [Project Structure](#project-structure)
5. [Coding Standards](#coding-standards)
6. [Submitting Changes](#submitting-changes)
7. [Reporting Bugs](#reporting-bugs)
8. [Suggesting Features](#suggesting-features)

## Code of Conduct

This project adheres to a code of conduct. By participating, you are expected to:

- Be respectful and inclusive
- Welcome newcomers and help them learn
- Focus on what is best for the community
- Show empathy towards other community members

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates.

When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce** the issue
- **Expected behavior** vs. **actual behavior**
- **Environment details** (OS, Python version, etc.)
- **Logs** if applicable
- **Screenshots** if helpful

### Suggesting Features

Feature requests are welcome! When suggesting a feature:

- **Use a clear and descriptive title**
- **Provide a detailed description** of the proposed feature
- **Explain why this feature would be useful**
- **Consider implementation details** if possible

### Code Contributions

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Test thoroughly
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## Development Setup

### Prerequisites

- Python 3.8 or higher
- Git
- Reddit API credentials (for testing)
- Telegram bot token (for testing)

### Setup Steps

1. **Clone your fork:**

```bash
git clone https://github.com/YOUR_USERNAME/reddit-telegram-popular-posts.git
cd reddit-telegram-popular-posts
```

2. **Create virtual environment:**

```bash
python -m venv venv

# Activate it
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate.bat
```

3. **Install dependencies:**

```bash
pip install -r requirements.txt
```

4. **Set up configuration:**

```bash
cp .env.example .env
# Edit .env with your test credentials
```

5. **Run tests:**

```bash
python test_setup.py
```

6. **Run the bot:**

```bash
python main.py
```

## Project Structure

```
reddit-telegram-popular-posts/
├── main.py              # Main orchestrator
├── config.py            # Configuration management
├── reddit_fetcher.py    # Reddit API integration
├── telegram_sender.py   # Telegram bot integration
├── database.py          # SQLite database handler
├── test_setup.py        # Setup verification script
├── requirements.txt     # Python dependencies
├── Dockerfile          # Docker image definition
├── docker-compose.yml  # Docker compose config
├── data/               # Database directory
├── logs/               # Logs directory
└── docs/               # Documentation
```

### Module Responsibilities

- **main.py**: Orchestrates the entire workflow, runs the main loop
- **config.py**: Loads and validates environment variables
- **reddit_fetcher.py**: Fetches posts from Reddit API using PRAW
- **telegram_sender.py**: Sends formatted messages to Telegram
- **database.py**: Manages SQLite database for tracking posted items

## Coding Standards

### Python Style Guide

This project follows [PEP 8](https://www.python.org/dev/peps/pep-0008/) with some specifics:

- **Line length**: 100 characters maximum
- **Indentation**: 4 spaces
- **Imports**: Grouped (standard library, third-party, local)
- **Docstrings**: Use for all functions, classes, and modules
- **Type hints**: Use where appropriate

### Example Code Style

```python
"""
Module docstring explaining the purpose.
"""
import os
import sys
from typing import List, Dict, Any

import praw
from telegram import Bot


def fetch_posts(subreddit: str, limit: int = 10) -> List[Dict[str, Any]]:
    """
    Fetch posts from a subreddit.

    Args:
        subreddit: Name of the subreddit
        limit: Maximum number of posts to fetch

    Returns:
        List of post dictionaries
    """
    # Implementation here
    pass
```

### Logging

Use proper logging levels:

```python
import logging

logger = logging.getLogger(__name__)

logger.debug("Detailed information for debugging")
logger.info("General informational messages")
logger.warning("Warning messages")
logger.error("Error messages")
logger.critical("Critical errors")
```

### Error Handling

Always handle exceptions appropriately:

```python
try:
    # Operation
    result = risky_operation()
except SpecificException as e:
    logger.error(f"Specific error occurred: {e}")
    # Handle or re-raise
except Exception as e:
    logger.error(f"Unexpected error: {e}", exc_info=True)
    # Handle gracefully
```

## Submitting Changes

### Commit Messages

Write clear, concise commit messages:

- Use present tense ("Add feature" not "Added feature")
- Capitalize the first letter
- No period at the end
- Reference issues when applicable

Good examples:

```
Add support for filtering by post flair
Fix duplicate posts being sent to Telegram
Update README with Docker instructions
Refactor database connection handling
```

### Pull Request Process

1. **Update documentation** if you've changed functionality
2. **Add tests** if applicable
3. **Ensure all tests pass**
4. **Update CHANGELOG** if you're adding features
5. **Request review** from maintainers

### Pull Request Template

```markdown
## Description

Brief description of changes

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing

How have you tested this?

## Checklist

- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No new warnings
- [ ] Tests added/updated
- [ ] All tests pass
```

## Testing

### Manual Testing

Before submitting:

1. **Test configuration validation:**

```bash
python -c "from config import Config; Config.validate()"
```

2. **Run setup tests:**

```bash
python test_setup.py
```

3. **Test with real APIs** (use test credentials):

```bash
python main.py
```

4. **Test Docker build:**

```bash
docker-compose build
docker-compose up
```

### Testing Checklist

- [ ] Configuration loading works
- [ ] Reddit API connection successful
- [ ] Telegram bot connection successful
- [ ] Posts are fetched correctly
- [ ] Filtering works as expected
- [ ] Database tracking works
- [ ] No duplicate posts sent
- [ ] Error handling works
- [ ] Logging is appropriate
- [ ] Docker build succeeds

## Areas for Contribution

Here are some areas where contributions would be particularly valuable:

### High Priority

- [ ] Add unit tests
- [ ] Add integration tests
- [ ] Improve error handling
- [ ] Add retry logic for API failures
- [ ] Implement post caching

### Medium Priority

- [ ] Support for multiple Telegram channels
- [ ] Add filtering by post flair
- [ ] Add filtering by keywords
- [ ] Support for Reddit collections
- [ ] Add health check endpoint
- [ ] Prometheus metrics

### Nice to Have

- [ ] Web dashboard for monitoring
- [ ] Support for Reddit multireddits
- [ ] Custom message templates
- [ ] Support for sending images
- [ ] Admin commands via Telegram
- [ ] Scheduled maintenance tasks

## Documentation

When adding features, update:

- **README.md**: If it affects basic usage
- **API_SETUP.md**: If it changes API setup
- **DEPLOYMENT.md**: If it affects deployment
- **Code comments**: For complex logic
- **Docstrings**: For all functions/classes

## Questions?

If you have questions:

1. Check existing documentation
2. Search existing issues
3. Open a new issue with the "question" label
4. Join discussions in existing issues

## Recognition

Contributors will be recognized in:

- The project README
- Release notes
- Git history

Thank you for contributing! 🎉

"""
Reddit API integration module.
Fetches popular posts from specified subreddits using PRAW.
"""
import logging
from typing import List, Dict, Any
import praw
from praw.exceptions import PRAWException

logger = logging.getLogger(__name__)


class RedditFetcher:
    """Handles fetching posts from Reddit API."""
    
    def __init__(
        self,
        client_id: str,
        client_secret: str,
        user_agent: str
    ):
        """
        Initialize Reddit API client.
        
        Args:
            client_id: Reddit API client ID
            client_secret: Reddit API client secret
            user_agent: User agent string for API requests
        """
        self.reddit = praw.Reddit(
            client_id=client_id,
            client_secret=client_secret,
            user_agent=user_agent
        )
        self.reddit.read_only = True  # Ensure read-only mode
        logger.info("Reddit API client initialized in read-only mode")
    
    def fetch_top_posts(
        self,
        subreddit_name: str,
        limit: int = 10,
        time_filter: str = "day"
    ) -> List[Dict[str, Any]]:
        """
        Fetch top posts from a subreddit.
        
        Args:
            subreddit_name: Name of the subreddit
            limit: Maximum number of posts to fetch
            time_filter: Time period for top posts (hour, day, week, month, year, all)
        
        Returns:
            List of post dictionaries with relevant information
        """
        posts = []
        
        try:
            subreddit = self.reddit.subreddit(subreddit_name)
            logger.info(f"Fetching top {limit} posts from r/{subreddit_name}")
            
            for submission in subreddit.top(time_filter=time_filter, limit=limit):
                post_data = {
                    "id": submission.id,
                    "title": submission.title,
                    "subreddit": subreddit_name,
                    "url": f"https://reddit.com{submission.permalink}",
                    "upvotes": submission.score,
                    "num_comments": submission.num_comments,
                    "author": str(submission.author) if submission.author else "[deleted]",
                    "created_utc": submission.created_utc,
                    "is_self": submission.is_self,
                    "selftext": submission.selftext if submission.is_self else None,
                    "link_url": submission.url if not submission.is_self else None,
                }
                posts.append(post_data)
            
            logger.info(f"Successfully fetched {len(posts)} posts from r/{subreddit_name}")
            
        except PRAWException as e:
            logger.error(f"Error fetching posts from r/{subreddit_name}: {e}")
        except Exception as e:
            logger.error(f"Unexpected error fetching posts from r/{subreddit_name}: {e}")
        
        return posts
    
    def fetch_from_multiple_subreddits(
        self,
        subreddit_names: List[str],
        limit: int = 10,
        time_filter: str = "day"
    ) -> List[Dict[str, Any]]:
        """
        Fetch top posts from multiple subreddits.
        
        Args:
            subreddit_names: List of subreddit names
            limit: Maximum number of posts to fetch per subreddit
            time_filter: Time period for top posts
        
        Returns:
            Combined list of posts from all subreddits
        """
        all_posts = []
        
        for subreddit_name in subreddit_names:
            posts = self.fetch_top_posts(subreddit_name, limit, time_filter)
            all_posts.extend(posts)
        
        # Sort by upvotes (descending)
        all_posts.sort(key=lambda x: x["upvotes"], reverse=True)
        
        logger.info(f"Fetched total of {len(all_posts)} posts from {len(subreddit_names)} subreddits")
        return all_posts
    
    def test_connection(self) -> bool:
        """
        Test Reddit API connection.
        
        Returns:
            True if connection is successful, False otherwise
        """
        try:
            # Try to access a public subreddit
            subreddit = self.reddit.subreddit("python")
            _ = subreddit.display_name
            logger.info("Reddit API connection test successful")
            return True
        except PRAWException as e:
            logger.error(f"Reddit API connection test failed: {e}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error during Reddit API connection test: {e}")
            return False

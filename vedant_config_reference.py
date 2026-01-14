"""
Configuration settings for GrowthOS Data Engine
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
RAPIDAPI_KEY = os.getenv('RAPIDAPI_KEY', '')
RAPIDAPI_HOST_TWITTER = "twitter241.p.rapidapi.com"
RAPIDAPI_HOST_LINKEDIN = "fresh-linkedin-scraper-api.p.rapidapi.com"

# Rate Limiting (in seconds)
TWITTER_RATE_LIMIT = int(os.getenv('TWITTER_RATE_LIMIT', 14400))  # 4 hours
LINKEDIN_RATE_LIMIT = int(os.getenv('LINKEDIN_RATE_LIMIT', 43200))  # 12 hours

# Twitter API Endpoints (Twttr API - twitter241)
TWITTER_ENDPOINTS = {
    'user': f"https://{RAPIDAPI_HOST_TWITTER}/user",
    'user_tweets': f"https://{RAPIDAPI_HOST_TWITTER}/user-tweets",
    'search': f"https://{RAPIDAPI_HOST_TWITTER}/search"  # Will need to verify this endpoint exists
}

# LinkedIn API Endpoints (Fresh LinkedIn Scraper API)
LINKEDIN_ENDPOINTS = {
    'profile': f"https://{RAPIDAPI_HOST_LINKEDIN}/api/v1/user/profile",
    'posts': f"https://{RAPIDAPI_HOST_LINKEDIN}/api/v1/user/posts",
    'search_posts': f"https://{RAPIDAPI_HOST_LINKEDIN}/api/v1/search/posts"
}

# Viral Discovery Settings
TWITTER_VIRAL = {
    'min_likes': 500,
    'time_window_hours': 24,
    'spam_filters': ['-filter:replies', '-filter:retweets', '-crypto', '-giveaway', '-airdrop'],
    'niches': ['AI', 'SaaS', 'Startups', 'Tech']  # Default niches to search
}

LINKEDIN_VIRAL = {
    'viral_threshold': 2.0,  # Percentage: (likes / followers) * 100
    'posts_per_influencer': 10,
    'target_influencers': [
        # Add LinkedIn profile URLs here
        # Example: 'https://www.linkedin.com/in/example-profile/'
    ]
}

# Data Storage
DATA_DIR = 'data'
USERS_FILE = os.path.join(DATA_DIR, 'users.json')
VIRAL_POSTS_FILE = os.path.join(DATA_DIR, 'viral_posts.json')

# Logging
LOG_DIR = 'logs'
ERROR_LOG = os.path.join(LOG_DIR, 'error.log')

# API Request Settings
REQUEST_TIMEOUT = 30  # seconds
MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds

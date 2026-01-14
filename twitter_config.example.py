# Example Twitter Configuration
# Copy this to twitter_config.py and add your API key

"""
Twitter Data Engine - Configuration
===================================
Production API Integration - Phase 3
"""

# Twitter API Credentials
RAPIDAPI_KEY = "YOUR_API_KEY_HERE"

# Twitter API Endpoints (twitter241)
API_ENDPOINTS = {
    "host": "twitter241.p.rapidapi.com",
    "user_profile_url": "https://twitter241.p.rapidapi.com/user",
    "user_tweets_url": "https://twitter241.p.rapidapi.com/user-tweets",
    "followers_url": "https://twitter241.p.rapidapi.com/followers",
    "tweet_detail_url": "https://twitter241.p.rapidapi.com/tweet-v2"
}

# Demo User for Dashboard
DEMO_USER = {
    'username': 'vedantbuilds',
    'twitter_url': 'https://x.com/vedantbuilds'
}

# Search Keywords (for viral discovery mode)
TWITTER_KEYWORDS = ['SaaS', 'MRR', 'VC Investment']

# Search Parameters
SEARCH_PARAMS = {
    'count': 20,  # Number of tweets to fetch
    'lang': 'en'
}

# Virality Settings
VIRALITY_SETTINGS = {
    'min_followers': 1000,
    'max_followers': 100000,
    'min_viral_score': 2.0
}

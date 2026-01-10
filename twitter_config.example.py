# Example Twitter Configuration
# Copy this to twitter_config.py and add your API key

"""
Twitter Data Engine - Configuration
===================================
"""

# Twitter API Credentials
RAPIDAPI_KEY = "YOUR_TWITTER_API_KEY_HERE"

# Twitter API Endpoints
API_ENDPOINTS = {
    "host": "twitter241.p.rapidapi.com",
    "search_url": "https://twitter241.p.rapidapi.com/search-v3"
}

# Search Keywords
TWITTER_KEYWORDS = ['SaaS', 'MRR', 'VC Investment']

# Search Parameters
SEARCH_PARAMS = {
    'min_likes': 200,
    'filter_replies': True,
    'filter_links': True,
    'only_text': True,
    'lang': 'en'
}

# Virality Settings
VIRALITY_SETTINGS = {
    'min_followers': 10000,
    'max_followers': 20000,
    'min_viral_score': 5.0
}

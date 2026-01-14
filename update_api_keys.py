"""
API Configuration Update Script
================================
Updates API keys in config files (which are gitignored)
"""

import os

# New API Key
NEW_API_KEY = "88fea8d261msha7cb3c6918feb7bp1e78f6jsn19227eb23ffe"

# Update twitter_config.py
twitter_config_content = f'''# Twitter Configuration
# Production API Integration

"""
Twitter Data Engine - Configuration
===================================
Production API Integration
"""

# Twitter API Credentials
RAPIDAPI_KEY = "{NEW_API_KEY}"

# Twitter API Endpoints (twitter241)
API_ENDPOINTS = {{
    "host": "twitter241.p.rapidapi.com",
    "user_profile_url": "https://twitter241.p.rapidapi.com/user",
    "user_tweets_url": "https://twitter241.p.rapidapi.com/user-tweets",
    "search_url": "https://twitter241.p.rapidapi.com/search-v3",
    "followers_url": "https://twitter241.p.rapidapi.com/followers",
    "tweet_detail_url": "https://twitter241.p.rapidapi.com/tweet-v2"
}}

# Demo User for Dashboard
DEMO_USER = {{
    'username': 'vedantbuilds',
    'twitter_url': 'https://x.com/vedantbuilds'
}}

# Search Parameters
SEARCH_PARAMS = {{
    'count': 20,  # Number of tweets to fetch
    'lang': 'en'
}}
'''

# Update linkedin_config.py with new API
linkedin_config_content = f'''# LinkedIn Configuration
# Production API Integration

"""
LinkedIn Data Engine - Configuration
====================================
Production API Integration - Fresh LinkedIn Scraper API
"""

# LinkedIn API Credentials
RAPIDAPI_KEY = "{NEW_API_KEY}"

# LinkedIn API Endpoints (fresh-linkedin-scraper-api)
API_ENDPOINTS = {{
    "host": "fresh-linkedin-scraper-api.p.rapidapi.com",
    "user_profile_url": "https://fresh-linkedin-scraper-api.p.rapidapi.com/api/v1/user/profile",
    "user_posts_url": "https://fresh-linkedin-scraper-api.p.rapidapi.com/api/v1/user/posts",
    "post_detail_url": "https://fresh-linkedin-scraper-api.p.rapidapi.com/api/v1/post/detail",
    "post_reactions_url": "https://fresh-linkedin-scraper-api.p.rapidapi.com/api/v1/post/reactions"
}}

# Demo User for Dashboard  
DEMO_USER = {{
    'username': 'vedantswami',
    'linkedin_url': 'https://www.linkedin.com/in/vedantswami/'
}}
'''

# Write files
with open('twitter_config.py', 'w') as f:
    f.write(twitter_config_content)
print("✅ Updated twitter_config.py")

with open('linkedin_config.py', 'w') as f:
    f.write(linkedin_config_content)
print("✅ Updated linkedin_config.py")

print("\n🔑 API Key Updated:", NEW_API_KEY[:20] + "...")

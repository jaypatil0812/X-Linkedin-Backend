# Example LinkedIn Configuration
# Copy this to linkedin_config.py and add your API key

"""
LinkedIn Data Engine - Configuration
====================================
Production API Integration - Phase 3
"""

# LinkedIn API Credentials
RAPIDAPI_KEY = "YOUR_API_KEY_HERE"

# LinkedIn API Endpoints (linkedin-data-api)
API_ENDPOINTS = {
    "host": "linkedin-data-api.p.rapidapi.com",
    "profile_url": "https://linkedin-data-api.p.rapidapi.com",
    "profile_posts_url": "https://linkedin-data-api.p.rapidapi.com/get-profile-posts",
    "connection_count_url": "https://linkedin-data-api.p.rapidapi.com/connection-count",
    "all_in_one_url": "https://linkedin-data-api.p.rapidapi.com/profile-data-connection-count-posts"
}

# Demo User for Dashboard  
DEMO_USER = {
    'username': 'vedantswami',
    'linkedin_url': 'https://www.linkedin.com/in/vedantswami/'
}

# LinkedIn Parameters
LINKEDIN_PARAMS = {
    'min_viral_score': 2.0,    # 2.0% threshold for viral content
    'posts_per_user': 10       # Fetch last 10 posts per influencer
}

# Target LinkedIn Profiles (5 Influencers) - for viral discovery mode
LINKEDIN_TARGETS = [
    'https://www.linkedin.com/in/justinwelsh',
    'https://www.linkedin.com/in/sahilbloom',
    'https://www.linkedin.com/in/houck',
    'https://www.linkedin.com/in/gregisenberg',
    'https://www.linkedin.com/in/danmartell'
]

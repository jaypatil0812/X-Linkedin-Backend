# Example LinkedIn Configuration
# Copy this to linkedin_config.py and add your API key

"""
LinkedIn Data Engine - Configuration
====================================
"""

# LinkedIn API Credentials
RAPIDAPI_KEY = "YOUR_LINKEDIN_API_KEY_HERE"

# LinkedIn API Endpoints
API_ENDPOINTS = {
    "host": "fresh-linkedin-scraper-api.p.rapidapi.com",
    "user_profile_url": "https://fresh-linkedin-scraper-api.p.rapidapi.com/api/v1/user/profile",
    "user_posts_url": "https://fresh-linkedin-scraper-api.p.rapidapi.com/api/v1/user/posts",
    "post_detail_url": "https://fresh-linkedin-scraper-api.p.rapidapi.com/api/v1/post/detail",
    "post_comments_url": "https://fresh-linkedin-scraper-api.p.rapidapi.com/api/v1/post/comments",
    "post_reactions_url": "https://fresh-linkedin-scraper-api.p.rapidapi.com/api/v1/post/reactions"
}

# Target LinkedIn Profiles (5 Influencers)
LINKEDIN_TARGETS = [
    'https://www.linkedin.com/in/justinwelsh',
    'https://www.linkedin.com/in/sahilbloom',
    'https://www.linkedin.com/in/houck',
    'https://www.linkedin.com/in/gregisenberg',
    'https://www.linkedin.com/in/danmartell'
]

# LinkedIn Parameters
LINKEDIN_PARAMS = {
    'min_viral_score': 2.0,    # 2.0% threshold for viral content
    'posts_per_user': 10       # Fetch last 10 posts per influencer
}

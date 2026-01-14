"""
Twitter User Engine - Fetch Twitter Data for Any User
=====================================================
Uses Twitter Search V3 to get recent tweets with rich metrics
"""

import requests
import json
import os
from datetime import datetime
import twitter_config as config


def fetch_twitter_data(username):
    """
    Fetch tweets from any Twitter user using Search V3 API.
    
    Args:
        username (str): Twitter username (without @ symbol, e.g., 'vedantbuilds')
    
    Returns:
        dict: Twitter API response data with tweets and metrics, or None if error
    """
    
    print("\n" + "="*70)
    print(f"Fetching Twitter Data for @{username}")
    print("="*70 + "\n")
    
    url = "https://twitter241.p.rapidapi.com/search-v3"
    
    # Query for last 20 posts, excluding replies
    querystring = {
        "q": f"from:{username} -filter:replies",
        "count": "20"
    }
    
    headers = {
        "X-RapidAPI-Key": config.RAPIDAPI_KEY,
        "X-RapidAPI-Host": "twitter241.p.rapidapi.com"
    }
    
    print(f"[1/2] Fetching last 20 tweets...")
    
    try:
        response = requests.get(url, headers=headers, params=querystring)
        response.raise_for_status()
        
        data = response.json()
        
        # Save raw response with dynamic filename
        os.makedirs("data", exist_ok=True)
        filename = f"data/twitter_user_{username}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"[2/2] Saved data to {filename}")
        
        # Print summary
        posts_count = len(data.get('posts', []))
        print("\n" + "="*70)
        print("SUCCESS")
        print("="*70)
        print(f"User: @{username}")
        print(f"Posts fetched: {posts_count}")
        print(f"File: {filename}")
        print("="*70 + "\n")
        
        return data
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching data: {e}")
        if hasattr(e, 'response') and hasattr(e.response, 'text'):
            print(f"Response: {e.response.text}")
        return None


if __name__ == "__main__":
    # Default test with vedantbuilds
    fetch_twitter_data("vedantbuilds")

"""
Twitter User Engine - Fetch Vedant's Tweets
===========================================
Uses Twitter Search V3 to get vedantbuilds' recent tweets
"""

import requests
import json
import os
from datetime import datetime
import twitter_config as config

def fetch_vedant_tweets():
    """Fetch tweets from @vedantbuilds using Search V3 API."""
    
    print("\n" + "="*70)
    print("Fetching Twitter Data for @vedantbuilds")
    print("="*70 + "\n")
    
    url = "https://twitter241.p.rapidapi.com/search-v3"
    
    querystring = {
        "q": "from:vedantbuilds -filter:replies",
        "count": "20"
    }
    
    headers = {
        "X-RapidAPI-Key": config.RAPIDAPI_KEY,
        "X-RapidAPI-Host": "twitter241.p.rapidapi.com"
    }
    
    print(f"[1/2] Fetching tweets...")
    
    try:
        response = requests.get(url, headers=headers, params=querystring)
        response.raise_for_status()
        
        data = response.json()
        
        # Save raw response
        os.makedirs("data", exist_ok=True)
        filename = "data/twitter_user_vedant.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"[2/2] Saved data to {filename}")
        
        # Print summary
        print("\n" + "="*70)
        print("SUCCESS")
        print("="*70)
        print(f"File: {filename}")
        print(f"Status: Data fetched and saved")
        print("="*70 + "\n")
        
        return data
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching data: {e}")
        if hasattr(e.response, 'text'):
            print(f"Response: {e.response.text}")
        return None


if __name__ == "__main__":
    fetch_vedant_tweets()

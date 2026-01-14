"""
LinkedIn User Engine - Fetch Vedant's LinkedIn Posts
===================================================
Uses Fresh LinkedIn Profile Data API to get vedantswami's posts
"""

import requests
import json
import os
from datetime import datetime
import linkedin_config as config

def fetch_vedant_linkedin():
    """Fetch LinkedIn posts from vedantswami profile."""
    
    print("\n" + "="*70)
    print("Fetching LinkedIn Data for vedantswami")
    print("="*70 + "\n")
    
    url = "https://fresh-linkedin-profile-data.p.rapidapi.com/get-profile-posts"
    
    querystring = {
        "linkedin_url": "https://www.linkedin.com/in/vedantswami/",
        "type": "posts"
    }
    
    headers = {
        "X-RapidAPI-Key": config.RAPIDAPI_KEY,
        "X-RapidAPI-Host": "fresh-linkedin-profile-data.p.rapidapi.com"
    }
    
    print(f"[1/2] Fetching posts...")
    
    try:
        response = requests.get(url, headers=headers, params=querystring)
        response.raise_for_status()
        
        data = response.json()
        
        # Save raw response
        os.makedirs("data", exist_ok=True)
        filename = "data/linkedin_user_vedant.json"
        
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
    fetch_vedant_linkedin()

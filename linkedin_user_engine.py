"""
LinkedIn User Engine - Fetch LinkedIn Data for Any User
=======================================================
Uses Fresh LinkedIn Scraper API to get posts with rich metrics
"""

import requests
import json
import os
import re
from datetime import datetime
import linkedin_config as config


def extract_username_from_url(profile_url):
    """
    Extract username/identifier from LinkedIn profile URL.
    
    Args:
        profile_url (str): LinkedIn profile URL (e.g., 'https://www.linkedin.com/in/vedantswami/')
    
    Returns:
        str: Username extracted from URL
    """
    # Extract the part after /in/
    match = re.search(r'/in/([^/]+)', profile_url)
    if match:
        return match.group(1).rstrip('/')
    # Fallback to a sanitized version of the full URL
    return profile_url.replace('https://', '').replace('http://', '').replace('/', '_')


def fetch_linkedin_data(profile_url):
    """
    Fetch LinkedIn posts from any profile using Fresh LinkedIn Scraper API.
    
    This API uses a two-step process:
    1. Get user profile to obtain URN
    2. Fetch posts using the URN
    
    Args:
        profile_url (str): Full LinkedIn profile URL (e.g., 'https://www.linkedin.com/in/vedantswami/')
    
    Returns:
        dict: LinkedIn API response data with posts and metrics, or None if error
    """
    
    username = extract_username_from_url(profile_url)
    
    print("\n" + "="*70)
    print(f"Fetching LinkedIn Data for {username}")
    print("="*70 + "\n")
    
    headers = {
        "X-RapidAPI-Key": config.RAPIDAPI_KEY,
        "X-RapidAPI-Host": "fresh-linkedin-scraper-api.p.rapidapi.com"
    }
    
    try:
        # Step 1: Get user profile to obtain URN
        print(f"[1/3] Fetching user profile...")
        profile_url_api = "https://fresh-linkedin-scraper-api.p.rapidapi.com/api/v1/user/profile"
        profile_params = {"username": username}
        
        profile_response = requests.get(profile_url_api, headers=headers, params=profile_params)
        profile_response.raise_for_status()
        profile_data = profile_response.json()
        
        # Extract URN from profile data
        if 'data' in profile_data and 'urn' in profile_data['data']:
            urn = profile_data['data']['urn']
            print(f"[2/3] User URN obtained: {urn}")
        else:
            print(f"❌ Could not extract URN from profile data")
            print(f"Profile response keys: {list(profile_data.keys())}")
            # Try to use the response anyway if it has posts
            if 'data' in profile_data:
                print("⚠️ Proceeding without URN...")
                urn = None
            else:
                return None
        
        # Step 2: Fetch posts using URN
        if urn:
            print(f"[3/3] Fetching posts for URN...")
            posts_url = "https://fresh-linkedin-scraper-api.p.rapidapi.com/api/v1/user/posts"
            posts_params = {"urn": urn, "page": "1"}
            
            posts_response = requests.get(posts_url, headers=headers, params=posts_params)
            posts_response.raise_for_status()
            posts_data = posts_response.json()
        else:
            # If no URN, use profile data if it contains posts
            posts_data = profile_data
        
        # Combine profile and posts data
        combined_data = {
            'user': profile_data.get('data', {}),
            'posts': [],
            'username': username,
            'fetched_at': datetime.now().isoformat()
        }
        
        # Extract posts from response
        if 'data' in posts_data:
            if isinstance(posts_data['data'], list):
                combined_data['posts'] = posts_data['data']
            elif 'posts' in posts_data['data']:
                combined_data['posts'] = posts_data['data']['posts']
        
        # Save raw response with dynamic filename
        os.makedirs("data", exist_ok=True)
        filename = f"data/linkedin_user_{username}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(combined_data, f, indent=2, ensure_ascii=False)
        
        # Print summary
        posts_count = len(combined_data.get('posts', []))
        print("\n" + "="*70)
        print("SUCCESS")
        print("="*70)
        print(f"User: {username}")
        print(f"URN: {urn if urn else 'N/A'}")
        print(f"Posts fetched: {posts_count}")
        print(f"File: {filename}")
        print("="*70 + "\n")
        
        return combined_data
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching data: {e}")
        if hasattr(e, 'response') and hasattr(e.response, 'text'):
            print(f"Response: {e.response.text}")
        return None


if __name__ == "__main__":
    # Default test with vedantswami
    fetch_linkedin_data("https://www.linkedin.com/in/vedantswami/")

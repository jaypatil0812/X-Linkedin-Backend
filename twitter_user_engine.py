"""
Twitter User Engine - Fetch Twitter Data for Any User
=====================================================
Uses Twitter241 API to get user profile and tweets with rich metrics
"""

import requests
import json
import os
from datetime import datetime
import twitter_config as config


def fetch_twitter_data(username):
    """
    Fetch tweets from any Twitter user using Twitter241 API.
    
    This API uses a two-step process:
    1. Get user profile to obtain user ID
    2. Fetch tweets using the user ID
    
    Args:
        username (str): Twitter username (without @ symbol, e.g., 'vedantbuilds')
    
    Returns:
        dict: Twitter API response data with tweets and metrics, or None if error
    """
    
    print("\n" + "="*70)
    print(f"Fetching Twitter Data for @{username}")
    print("="*70 + "\n")
    
    headers = {
        "X-RapidAPI-Key": config.RAPIDAPI_KEY,
        "X-RapidAPI-Host": "twitter241.p.rapidapi.com"
    }
    
    try:
        # Step 1: Get user profile to obtain user ID
        print(f"[1/3] Fetching user profile...")
        user_url = "https://twitter241.p.rapidapi.com/user"
        user_params = {"username": username}
        
        user_response = requests.get(user_url, headers=headers, params=user_params)
        user_response.raise_for_status()
        user_data = user_response.json()
        
        # Extract user ID and profile info
        if 'result' in user_data and 'data' in user_data['result'] and 'user' in user_data['result']['data']:
            user_info = user_data['result']['data']['user']['result']
            user_id = user_info.get('rest_id')
            print(f"[2/3] User ID obtained: {user_id}")
        else:
            print(f"❌ Could not extract user ID from profile data")
            print(f"Response structure: {list(user_data.keys())}")
            return None
        
        # Step 2: Fetch tweets using user ID
        print(f"[3/3] Fetching last 20 tweets...")
        tweets_url = "https://twitter241.p.rapidapi.com/user-tweets"
        tweets_params = {"user": user_id, "count": "20"}
        
        tweets_response = requests.get(tweets_url, headers=headers, params=tweets_params)
        tweets_response.raise_for_status()
        tweets_data = tweets_response.json()
        
        # Combine user profile and tweets data
        combined_data = {
            'user': {
                'id': user_id,
                'name': user_info.get('legacy', {}).get('name', username),
                'username': username,
                'followers': user_info.get('legacy', {}).get('followers_count', 0),
                'following': user_info.get('legacy', {}).get('friends_count', 0),
                'description': user_info.get('legacy', {}).get('description', ''),
                'profile_image_url': user_info.get('legacy', {}).get('profile_image_url_https', '')
            },
            'posts': [],
            'fetched_at': datetime.now().isoformat()
        }
        
        # Extract tweets from response
        if 'result' in tweets_data:
            # Navigate the Twitter API response structure
            timeline = tweets_data.get('result', {}).get('timeline', {})
            instructions = timeline.get('instructions', [])
            
            for instruction in instructions:
                if instruction.get('type') == 'TimelineAddEntries':
                    entries = instruction.get('entries', [])
                    for entry in entries:
                        if entry.get('content', {}).get('entryType') == 'TimelineTimelineItem':
                            item_content = entry.get('content', {}).get('itemContent', {})
                            if 'tweet_results' in item_content:
                                tweet_result = item_content['tweet_results'].get('result', {})
                                if 'legacy' in tweet_result:
                                    legacy = tweet_result['legacy']
                                    combined_data['posts'].append({
                                        'id': legacy.get('id_str', ''),
                                        'text': legacy.get('full_text', ''),
                                        'likes': legacy.get('favorite_count', 0),
                                        'retweets': legacy.get('retweet_count', 0),
                                        'replies': legacy.get('reply_count', 0),
                                        'views': legacy.get('view_count', 0),
                                        'created_at': legacy.get('created_at', '')
                                    })
        
        # Save raw response with dynamic filename
        os.makedirs("data", exist_ok=True)
        filename = f"data/twitter_user_{username}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(combined_data, f, indent=2, ensure_ascii=False)
        
        # Print summary
        posts_count = len(combined_data.get('posts', []))
        print("\n" + "="*70)
        print("SUCCESS")
        print("="*70)
        print(f"User: @{username}")
        print(f"User ID: {user_id}")
        print(f"Posts fetched: {posts_count}")
        print(f"File: {filename}")
        print("="*70 + "\n")
        
        return combined_data
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching data: {e}")
        if hasattr(e, 'response') and hasattr(e.response, 'text'):
            print(f"Response: {e.response.text[:500]}")
        return None


if __name__ == "__main__":
    # Default test with vedantbuilds
    fetch_twitter_data("vedantbuilds")

"""
User Data Ingestion Module
Fetches user profiles and recent posts from Twitter and LinkedIn
"""
from typing import Dict, Optional, List
import config
from modules.utils import (
    make_api_request, 
    save_json, 
    load_json, 
    get_current_timestamp,
    log_error,
    log_info
)


def fetch_twitter_user(username: str) -> Optional[Dict]:
    """
    Fetch Twitter user profile and recent tweets
    
    Args:
        username: Twitter handle (without @)
    
    Returns:
        Dict with user data or None if failed
    """
    log_info(f"Fetching Twitter user: @{username}")
    
    # Fetch user details using /user endpoint (GET with username parameter)
    user_response = make_api_request(
        config.TWITTER_ENDPOINTS['user'],
        params={'username': username},
        method='GET'
    )
    
    if not user_response or 'result' not in user_response:
        log_error(f"Failed to fetch Twitter user details for @{username}")
        return None
    
    # Extract user data from response
    user_data_raw = user_response.get('result', {}).get('data', {}).get('user', {}).get('result', {})
    if not user_data_raw:
        log_error(f"No user data returned for @{username}")
        return None
    
    # Get legacy user data (contains most profile info)
    legacy = user_data_raw.get('legacy', {})
    user_id = user_data_raw.get('rest_id', '')
    
    # Fetch user tweets using user ID
    tweets_response = make_api_request(
        config.TWITTER_ENDPOINTS['user_tweets'],
        params={'user': user_id, 'count': 20},
        method='GET'
    )
    
    # Extract tweet texts
    tweets_text = []
    if tweets_response and 'timeline' in tweets_response:
        timeline = tweets_response.get('timeline', [])
        for item in timeline[:20]:
            tweet_legacy = item.get('content', {}).get('itemContent', {}).get('tweet_results', {}).get('result', {}).get('legacy', {})
            if tweet_legacy:
                tweets_text.append(tweet_legacy.get('full_text', ''))
    
    # Build user data structure
    user_data = {
        'platform': 'twitter',
        'handle': username,
        'bio': legacy.get('description', ''),
        'follower_count': legacy.get('followers_count', 0),
        'profile_pic': legacy.get('profile_image_url_https', ''),
        'last_20_tweets': tweets_text,
        'fetched_at': get_current_timestamp()
    }
    
    log_info(f"Successfully fetched Twitter user @{username} with {len(tweets_text)} tweets")
    return user_data


def fetch_linkedin_user(linkedin_url: str) -> Optional[Dict]:
    """
    Fetch LinkedIn user profile and recent posts
    
    Args:
        linkedin_url: Full LinkedIn profile URL or username
    
    Returns:
        Dict with user data or None if failed
    """
    log_info(f"Fetching LinkedIn profile: {linkedin_url}")
    
    # Extract username from URL if full URL provided
    # URL format: https://www.linkedin.com/in/username/
    username = linkedin_url.strip('/').split('/')[-1]
    
    # Fetch profile details (Fresh LinkedIn Scraper uses username parameter)
    profile = make_api_request(
        config.LINKEDIN_ENDPOINTS['profile'],
        params={'username': username},
        method='GET'
    )
    
    if not profile or not profile.get('success') or 'data' not in profile:
        log_error(f"Failed to fetch LinkedIn profile for {linkedin_url}")
        return None
    
    profile_data = profile.get('data', {})
    user_urn = profile_data.get('urn', '')
    
    # Fetch profile posts using URN
    posts_data = []
    if user_urn:
        posts_response = make_api_request(
            config.LINKEDIN_ENDPOINTS['posts'],
            params={'urn': user_urn, 'page': 1},
            method='GET'
        )
        
        if posts_response and posts_response.get('success') and 'data' in posts_response:
            for post in posts_response.get('data', [])[:20]:
                posts_data.append({
                    'text': post.get('text', post.get('commentary', '')),
                    'likes': post.get('numLikes', post.get('likes', 0)),
                    'comments': post.get('numComments', post.get('comments', 0)),
                    'shares': post.get('numShares', post.get('shares', 0)),
                    'url': post.get('url', '')
                })
    
    # Build user data structure
    user_data = {
        'platform': 'linkedin',
        'url': linkedin_url,
        'username': username,
        'headline': profile_data.get('headline', ''),
        'about': profile_data.get('about', profile_data.get('summary', '')),
        'follower_count': profile_data.get('followersCount', 0),
        'posts': posts_data,
        'fetched_at': get_current_timestamp()
    }
    
    log_info(f"Successfully fetched LinkedIn profile with {len(posts_data)} posts")
    return user_data


def save_user_data(user_data: Dict, platform: str) -> bool:
    """
    Save or update user data in users.json
    
    Args:
        user_data: User data dict
        platform: 'twitter' or 'linkedin'
    
    Returns:
        True if successful, False otherwise
    """
    # Load existing data
    users = load_json(config.USERS_FILE)
    
    # Find if user already exists and update, or append new
    user_identifier = user_data.get('handle') if platform == 'twitter' else user_data.get('url')
    updated = False
    
    for i, user in enumerate(users):
        if user.get('platform') == platform:
            existing_id = user.get('handle') if platform == 'twitter' else user.get('url')
            if existing_id == user_identifier:
                users[i] = user_data
                updated = True
                log_info(f"Updated existing {platform} user: {user_identifier}")
                break
    
    if not updated:
        users.append(user_data)
        log_info(f"Added new {platform} user: {user_identifier}")
    
    # Save to file
    return save_json(config.USERS_FILE, users)


def fetch_and_save_twitter_user(username: str) -> bool:
    """
    Convenience function to fetch and save Twitter user data
    
    Args:
        username: Twitter handle
    
    Returns:
        True if successful, False otherwise
    """
    user_data = fetch_twitter_user(username)
    if user_data:
        return save_user_data(user_data, 'twitter')
    return False


def fetch_and_save_linkedin_user(linkedin_url: str) -> bool:
    """
    Convenience function to fetch and save LinkedIn user data
    
    Args:
        linkedin_url: LinkedIn profile URL
    
    Returns:
        True if successful, False otherwise
    """
    user_data = fetch_linkedin_user(linkedin_url)
    if user_data:
        return save_user_data(user_data, 'linkedin')
    return False


if __name__ == '__main__':
    # Test with example users
    print("Testing Twitter user fetch...")
    fetch_and_save_twitter_user('elonmusk')
    
    print("\nTesting LinkedIn user fetch...")
    # Add a test LinkedIn URL here
    # fetch_and_save_linkedin_user('https://www.linkedin.com/in/example/')

"""
GrowthOS Data Engine - Twitter Viral Content Fetcher
====================================================
Fetches viral content from Twitter using RapidAPI and saves it locally.
"""

import requests
import json
import os
from datetime import datetime
import twitter_config as config


def build_search_query(keyword, params=None):
    """
    Build a dynamic Twitter search query based on configuration parameters.
    
    Args:
        keyword (str): The main search keyword
        params (dict): Search parameters (uses config.SEARCH_PARAMS if None)
    
    Returns:
        str: Formatted search query with filters
    """
    if params is None:
        params = config.SEARCH_PARAMS
    
    # Start with the base keyword
    query_parts = [keyword]
    
    # Add minimum likes filter
    min_likes = params.get('min_likes')
    if min_likes and min_likes > 0:
        query_parts.append(f"min_faves:{min_likes}")
    
    # Filter out replies (only get original tweets)
    if params.get('filter_replies', False):
        query_parts.append("-filter:replies")
    
    # Filter out posts with external links
    if params.get('filter_links', False):
        query_parts.append("-filter:links")
    
    # Only text posts (exclude media - images/videos)
    # This is for analyzing pure copy without visual distractions
    if params.get('only_text', False):
        query_parts.append("-filter:media")
    
    # Language filter
    lang = params.get('lang')
    if lang:
        query_parts.append(f"lang:{lang}")
    
    # Join all parts with spaces
    final_query = " ".join(query_parts)
    
    return final_query


def fetch_and_save_twitter_data(keyword, min_likes=None):
    """
    Fetch viral tweets for a given keyword, filter by engagement, and save to local storage.
    
    Args:
        keyword (str): Search term to query on Twitter
        min_likes (int): Minimum number of likes (uses config.SEARCH_PARAMS if None)
    
    Returns:
        int: Number of viral tweets found and saved
    """
    print("\n" + "="*70)
    print(f"GrowthOS Data Engine - Fetching Viral Tweets")
    print("="*70)
    print(f"Search Keyword: '{keyword}'")
    print(f"Active Filters:")
    
    # Get search parameters
    search_params = config.SEARCH_PARAMS.copy()
    
    # Override min_likes if explicitly provided
    if min_likes is not None:
        search_params['min_likes'] = min_likes
    
    # Display active filters
    print(f"  - Min Likes: {search_params.get('min_likes', 'None')}")
    print(f"  - Filter Replies: {search_params.get('filter_replies', False)}")
    print(f"  - Filter Links: {search_params.get('filter_links', False)}")
    print(f"  - Only Text (No Media): {search_params.get('only_text', False)}")
    print(f"  - Language: {search_params.get('lang', 'All')}")
    print("="*70)
    
    # Build dynamic search query
    search_query = build_search_query(keyword, search_params)
    
    print(f"\n[DEBUG] Generated Query String: '{search_query}'")
    print(f"[DEBUG] This will be sent to Twitter API\n")
    
    # API request parameters
    querystring = {
        "type": "Top",           # Get top/viral tweets
        "count": "20",           # Number of tweets to fetch
        "query": search_query    # Dynamic query with filters
    }
    
    # API request headers
    headers = {
        "x-rapidapi-key": config.RAPIDAPI_KEY,
        "x-rapidapi-host": config.API_ENDPOINTS["host"]
    }
    
    try:
        # Make the API request
        print("[*] Connecting to Twitter API via RapidAPI...")
        response = requests.get(
            config.API_ENDPOINTS["search_url"],
            headers=headers,
            params=querystring
        )
        
        # Check if request was successful
        response.raise_for_status()
        print(f"[OK] API Response: Status Code {response.status_code}\n")
        
        # Parse JSON response
        data = response.json()
        
        # Extract and filter tweets
        print("[*] Parsing and filtering tweets...")
        viral_tweets = parse_and_filter_tweets(data, search_params.get('min_likes', 200))
        
        if viral_tweets:
            # Save to local storage
            save_to_local_storage(viral_tweets, keyword)
            print(f"\n[OK] Successfully found and saved {len(viral_tweets)} viral tweets!")
        else:
            print(f"\n[!] No viral tweets found matching the criteria (>{min_likes} likes)")
        
        return len(viral_tweets)
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error connecting to Twitter API: {e}")
        return 0
    except json.JSONDecodeError as e:
        print(f"❌ Error parsing JSON response: {e}")
        return 0
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return 0


def parse_and_filter_tweets(api_response, min_likes=200):
    """
    Parse the complex Twitter API response and extract relevant tweet data.
    Apply filters to keep only viral content.
    
    Args:
        api_response (dict): Raw API response from Twitter
        min_likes (int): Minimum like count threshold
    
    Returns:
        list: List of filtered tweet dictionaries
    """
    viral_tweets = []
    
    try:
        # Navigate the Twitter API V3 response structure
        # Structure: result -> timeline_response -> timeline -> instructions -> entries
        
        if not isinstance(api_response, dict):
            print("[!] Unexpected response format")
            return viral_tweets
        
        # Get the timeline structure
        result = api_response.get('result', {})
        timeline_response = result.get('timeline_response', {})
        timeline = timeline_response.get('timeline', {})
        instructions = timeline.get('instructions', [])
        
        if not instructions:
            print("[!] No timeline instructions found in response")
            return viral_tweets
        
        # Loop through instructions to find entries
        for instruction in instructions:
            if instruction.get('__typename') == 'TimelineAddEntries':
                entries = instruction.get('entries', [])
                
                for entry in entries:
                    entry_id = entry.get('entry_id', '')
                    
                    # Skip non-tweet entries (user modules, promotions, etc.)
                    if not entry_id.startswith('tweet-'):
                        continue
                    
                    # Extract tweet data
                    content = entry.get('content', {})
                    
                    # Handle TimelineTimelineItem structure
                    if content.get('__typename') == 'TimelineTimelineItem':
                        timeline_content = content.get('content', {})
                        tweet_results = timeline_content.get('tweet_results', {})
                        tweet = tweet_results.get('result', {})
                        
                        if not tweet or tweet.get('__typename') != 'Tweet':
                            continue
                        
                        # Extract tweet details
                        details = tweet.get('details', {})
                        counts = tweet.get('counts', {})
                        core = tweet.get('core', {})
                        user_results = core.get('user_results', {})
                        user = user_results.get('result', {})
                        user_core = user.get('core', {})
                        
                        # Get tweet metadata
                        tweet_text = details.get('full_text', '')
                        like_count = counts.get('favorite_count', 0)
                        reply_count = counts.get('reply_count', 0)
                        retweet_count = counts.get('retweet_count', 0)
                        
                        # Get author info
                        author_handle = user_core.get('screen_name', 'unknown')
                        author_name = user_core.get('name', 'Unknown')
                        
                        # Get follower count for virality filtering
                        # Path: user -> legacy -> followers_count (or relationship_counts -> followers)
                        user_legacy = user.get('legacy', {})
                        relationship_counts = user.get('relationship_counts', {})
                        author_followers = user_legacy.get('followers_count') or relationship_counts.get('followers', 0)
                        
                        # Get tweet ID for URL construction
                        tweet_id = tweet.get('rest_id', '')
                        tweet_url = f"https://twitter.com/{author_handle}/status/{tweet_id}" if tweet_id else ""
                        
                        # Check if this is a reply (details may contain reply info)
                        # For now, we'll accept all tweets since API doesn't clearly indicate replies
                        
                        # Apply filters
                        # Filter 1: Must have more than min_likes
                        if like_count <= min_likes:
                            continue
                        
                        # Filter 2: Follower range filtering (target aspiring creators)
                        min_followers = config.VIRALITY_SETTINGS.get('min_followers', 0)
                        max_followers = config.VIRALITY_SETTINGS.get('max_followers', float('inf'))
                        
                        if author_followers < min_followers:
                            print(f"  [SKIP] @{author_handle} (Too few followers: {author_followers:,})")
                            continue
                        
                        if author_followers > max_followers:
                            print(f"  [SKIP] @{author_handle} (Too many followers: {author_followers:,})")
                            continue
                        
                        # Filter 3: Calculate and check virality score
                        # Virality Score = (likes / followers) * 100
                        viral_score = 0.0
                        if author_followers > 0:
                            viral_score = (like_count / author_followers) * 100
                        
                        min_viral_score = config.VIRALITY_SETTINGS.get('min_viral_score', 0.0)
                        if viral_score < min_viral_score:
                            print(f"  [SKIP] @{author_handle} (Low virality: {viral_score:.2f}% < {min_viral_score}%)")
                            continue
                        
                        # Create clean tweet object
                        tweet_data = {
                            'text': tweet_text,
                            'likes': like_count,
                            'replies': reply_count,
                            'retweets': retweet_count,
                            'author': author_handle,
                            'author_name': author_name,
                            'author_followers': author_followers,
                            'viral_score': round(viral_score, 2),
                            'url': tweet_url,
                            'tweet_id': tweet_id
                        }
                        
                        viral_tweets.append(tweet_data)
                        print(f"  [+] FOUND GEM: @{author_handle} ({author_followers:,} followers, {like_count:,} likes) -> Score: {viral_score:.2f}%")
        
        return viral_tweets
        
    except Exception as e:
        print(f"[!] Error parsing tweets: {e}")
        import traceback
        traceback.print_exc()
        return viral_tweets


def save_to_local_storage(tweets, keyword):
    """
    Save filtered viral tweets to a JSON file in the data/ directory.
    
    Args:
        tweets (list): List of tweet dictionaries
        keyword (str): Search keyword (used in metadata)
    """
    # Create data directory if it doesn't exist
    os.makedirs("data", exist_ok=True)
    
    # Generate filename with current date
    current_date = datetime.now().strftime("%Y-%m-%d")
    filename = f"data/twitter_viral_{current_date}.json"
    
    # Prepare data structure with metadata
    output_data = {
        'metadata': {
            'date_fetched': datetime.now().isoformat(),
            'keyword': keyword,
            'total_tweets': len(tweets),
            'min_likes_filter': config.MIN_FAVORITES
        },
        'tweets': tweets
    }
    
    # Save to file (append if file exists with same date)
    if os.path.exists(filename):
        # Load existing data
        with open(filename, 'r', encoding='utf-8') as f:
            existing_data = json.load(f)
        
        # Append new tweets
        existing_data['tweets'].extend(tweets)
        existing_data['metadata']['total_tweets'] = len(existing_data['tweets'])
        
        # Save updated data
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(existing_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n[SAVED] Appended to existing file: {filename}")
    else:
        # Create new file
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n[SAVED] Created new file: {filename}")


def main():
    """
    Main execution function.
    """
    print("\n" + "="*70)
    print("GrowthOS Data Engine - Phase 1")
    print("="*70)
    
    # Verify API key is configured
    if config.RAPIDAPI_KEY == "your_rapidapi_key_here":
        print("\n[!] WARNING: Please add your RapidAPI key to config.py first!")
        print("   Open config.py and replace 'your_rapidapi_key_here' with your actual key.\n")
        return
    
    # Fetch and save viral tweets for 'SaaS' keyword
    keyword = "SaaS"
    viral_count = fetch_and_save_twitter_data(keyword)  # Uses config.SEARCH_PARAMS
    
    # Summary
    print("\n" + "="*70)
    print("EXECUTION SUMMARY")
    print("="*70)
    print(f"Keyword Searched: '{keyword}'")
    print(f"Viral Tweets Found: {viral_count}")
    print(f"Storage Location: data/twitter_viral_{datetime.now().strftime('%Y-%m-%d')}.json")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()

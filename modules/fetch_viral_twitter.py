"""
Twitter Viral Discovery Module
Searches for high-engagement tweets in specific niches
"""
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import config
from modules.utils import (
    make_api_request,
    save_json,
    load_json,
    get_current_timestamp,
    log_error,
    log_info
)


def build_search_query(niche: str, min_likes: int = None, hours_ago: int = 24) -> str:
    """
    Build optimized search query with spam filters
    
    Args:
        niche: Topic to search for
        min_likes: Minimum likes threshold
        hours_ago: Search posts from last N hours
    
    Returns:
        Formatted search query string
    """
    if min_likes is None:
        min_likes = config.TWITTER_VIRAL['min_likes']
    
    # Calculate date for time filter
    since_date = (datetime.now() - timedelta(hours=hours_ago)).strftime('%Y-%m-%d')
    
    # Build query with filters
    query_parts = [f'"{niche}"']
    query_parts.append(f'min_faves:{min_likes}')
    
    # Add spam filters
    query_parts.extend(config.TWITTER_VIRAL['spam_filters'])
    
    # Add time filter
    query_parts.append(f'since:{since_date}')
    
    return ' '.join(query_parts)


def search_viral_tweets(niche: str, min_likes: int = None) -> List[Dict]:
    """
    Search for viral tweets in a specific niche
    
    Args:
        niche: Topic to search for (e.g., 'AI', 'SaaS')
        min_likes: Minimum likes threshold (default from config)
    
    Returns:
        List of viral tweet dicts
    """
    if min_likes is None:
        min_likes = config.TWITTER_VIRAL['min_likes']
    
    # Build search query (twitter241 search endpoint uses simple query string)
    query = niche
    
    log_info(f"Searching Twitter for: {query}")
    
    # Make search request using /search endpoint (GET request)
    search_results = make_api_request(
        config.TWITTER_ENDPOINTS['search'],
        params={
            'query': query,
            'type': 'Top',  # Get top tweets
            'count': 50
        },
        method='GET'
    )
    
    if not search_results or 'result' not in search_results:
        log_error(f"Search failed for niche: {niche}")
        return []
    
    viral_tweets = []
    
    # Navigate the complex nested structure: result.timeline.instructions[].entries[]
    result = search_results.get('result', {})
    timeline = result.get('timeline', {})
    instructions = timeline.get('instructions', [])
    
    for instruction in instructions:
        if instruction.get('type') == 'TimelineAddEntries':
            entries = instruction.get('entries', [])
            
            for entry in entries:
                content = entry.get('content', {})
                
                # Look for TimelineTimelineItem entries (actual tweets)
                if content.get('entryType') == 'TimelineTimelineItem':
                    item_content = content.get('itemContent', {})
                    
                    if item_content.get('itemType') == 'TimelineTweet':
                        tweet_results = item_content.get('tweet_results', {})
                        tweet_result = tweet_results.get('result', {})
                        
                        if not tweet_result:
                            continue
                        
                        # Extract tweet data
                        legacy = tweet_result.get('legacy', {})
                        user_results = tweet_result.get('core', {}).get('user_results', {}).get('result', {})
                        user_legacy = user_results.get('legacy', {})
                        user_core = user_results.get('core', {})
                        
                        # Extract and validate tweet data
                        likes = legacy.get('favorite_count', 0)
                        retweets = legacy.get('retweet_count', 0)
                        text = legacy.get('full_text', '')
                        
                        # Skip if below threshold
                        if likes < min_likes:
                            continue
                        
                        # Quality check: avoid suspicious engagement ratios
                        if retweets > 0 and likes / retweets > 100:
                            log_info(f"Skipping suspicious tweet with ratio {likes}/{retweets}")
                            continue
                        
                        # Build tweet data
                        tweet_id = tweet_result.get('rest_id', '')
                        screen_name = user_core.get('screen_name', user_legacy.get('screen_name', ''))
                        
                        tweet_data = {
                            'platform': 'twitter',
                            'tweet_id': tweet_id,
                            'author': screen_name,
                            'author_followers': user_legacy.get('followers_count', 0),
                            'text': text[:500],  # Truncate very long tweets
                            'likes': likes,
                            'retweets': retweets,
                            'replies': legacy.get('reply_count', 0),
                            'url': f"https://twitter.com/{screen_name}/status/{tweet_id}" if screen_name and tweet_id else '',
                            'created_at': legacy.get('created_at', ''),
                            'discovered_at': get_current_timestamp(),
                            'niche': niche,
                            'search_query': query
                        }
                        
                        viral_tweets.append(tweet_data)
    
    log_info(f"Found {len(viral_tweets)} viral tweets for niche '{niche}'")
    return viral_tweets


def discover_and_save_viral_tweets(niches: List[str] = None, min_likes: int = None) -> Dict:
    """
    Discover viral tweets across multiple niches and save to file
    
    Args:
        niches: List of niches to search (default from config)
        min_likes: Minimum likes threshold (default from config)
    
    Returns:
        Dict with statistics about discovery
    """
    if niches is None:
        niches = config.TWITTER_VIRAL['niches']
    
    # Load existing viral posts
    all_viral_posts = load_json(config.VIRAL_POSTS_FILE)
    
    stats = {
        'total_found': 0,
        'new_posts': 0,
        'by_niche': {}
    }
    
    for niche in niches:
        viral_tweets = search_viral_tweets(niche, min_likes)
        stats['by_niche'][niche] = len(viral_tweets)
        stats['total_found'] += len(viral_tweets)
        
        # Add new tweets (avoid duplicates by tweet_id)
        existing_ids = {post.get('tweet_id') for post in all_viral_posts if post.get('platform') == 'twitter'}
        
        for tweet in viral_tweets:
            if tweet.get('tweet_id') not in existing_ids:
                all_viral_posts.append(tweet)
                stats['new_posts'] += 1
    
    # Save updated viral posts
    if save_json(config.VIRAL_POSTS_FILE, all_viral_posts):
        log_info(f"Twitter viral discovery complete: {stats['total_found']} found, {stats['new_posts']} new")
    else:
        log_error("Failed to save viral tweets")
    
    return stats


def validate_viral_quality(min_posts_required: int = 5) -> bool:
    """
    Validate that viral discovery meets quality standards
    
    Args:
        min_posts_required: Minimum number of viral posts required
    
    Returns:
        True if quality standards met, False otherwise
    """
    viral_posts = load_json(config.VIRAL_POSTS_FILE)
    
    # Filter for recent Twitter posts (last 24 hours)
    recent_twitter_posts = []
    cutoff_time = datetime.now() - timedelta(hours=24)
    
    for post in viral_posts:
        if post.get('platform') != 'twitter':
            continue
        
        discovered_at = datetime.fromisoformat(post.get('discovered_at', ''))
        if discovered_at > cutoff_time:
            recent_twitter_posts.append(post)
    
    log_info(f"Quality check: {len(recent_twitter_posts)} recent Twitter viral posts")
    
    if len(recent_twitter_posts) < min_posts_required:
        log_error(f"Quality check FAILED: Need {min_posts_required} posts, found {len(recent_twitter_posts)}")
        return False
    
    log_info("Quality check PASSED")
    return True


if __name__ == '__main__':
    # Test viral discovery
    print("Testing Twitter viral discovery...")
    stats = discover_and_save_viral_tweets(['AI'])
    print(f"Stats: {stats}")
    
    print("\nValidating quality...")
    validate_viral_quality()

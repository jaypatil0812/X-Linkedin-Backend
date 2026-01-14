"""
LinkedIn Viral Discovery Module
Finds high-engagement posts from target influencers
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


def calculate_viral_score(post_likes: int, author_followers: int) -> float:
    """
    Calculate viral score as percentage of engagement
    
    Args:
        post_likes: Number of likes on the post
        author_followers: Number of followers the author has
    
    Returns:
        Viral score percentage
    """
    if author_followers == 0:
        return 0.0
    
    return (post_likes / author_followers) * 100


def fetch_influencer_posts(linkedin_url: str, num_posts: int = 10) -> List[Dict]:
    """
    Fetch recent posts from a LinkedIn influencer
    
    Args:
        linkedin_url: LinkedIn profile URL
        num_posts: Number of recent posts to fetch
    
    Returns:
        List of post dicts with viral scores
    """
    log_info(f"Fetching posts from: {linkedin_url}")
    
    # First get profile to get follower count
    profile = make_api_request(
        config.LINKEDIN_ENDPOINTS['profile'],
        params={'url': linkedin_url},
        method='GET'
    )
    
    if not profile or not profile.get('success') or 'data' not in profile:
        log_error(f"Failed to fetch profile for {linkedin_url}")
        return []
    
    profile_data = profile.get('data', {})
    author_followers = profile_data.get('followerCount', profile_data.get('followersCount', 0))
    author_name = profile_data.get('full_name', profile_data.get('fullName', 'Unknown'))
    
    # Fetch posts
    posts_response = make_api_request(
        config.LINKEDIN_ENDPOINTS['posts'],
        params={'url': linkedin_url, 'start': 0},
        method='GET'
    )
    
    if not posts_response or not posts_response.get('success') or 'data' not in posts_response:
        log_error(f"Failed to fetch posts for {linkedin_url}")
        return []
    
    viral_posts = []
    posts_data = posts_response.get('data', [])[:num_posts]
    
    for post in posts_data:
        post_likes = post.get('total_likes', post.get('numLikes', 0))
        viral_score = calculate_viral_score(post_likes, author_followers)
        
        post_data = {
            'platform': 'linkedin',
            'post_id': post.get('post_id', post.get('postId', '')),
            'author': author_name,
            'author_url': linkedin_url,
            'author_followers': author_followers,
            'text': post.get('text', '')[:500],  # Truncate long posts
            'likes': post_likes,
            'comments': post.get('num_comments', post.get('numComments', 0)),
            'shares': post.get('num_shares', post.get('numShares', 0)),
            'viral_score': round(viral_score, 2),
            'url': post.get('post_url', post.get('url', '')),
            'posted_at': post.get('posted_at', post.get('postedAt', '')),
            'discovered_at': get_current_timestamp()
        }
        
        viral_posts.append(post_data)
    
    log_info(f"Fetched {len(viral_posts)} posts from {author_name}")
    return viral_posts


def discover_viral_linkedin_posts(
    keywords: List[str] = None,
    viral_threshold: float = None
) -> Dict:
    """
    Discover viral posts from LinkedIn by searching keywords
    
    Args:
        keywords: List of keywords to search (uses niches if not provided)
        viral_threshold: Minimum viral score percentage (default from config)
    
    Returns:
        Dict with discovery statistics
    """
    if keywords is None:
        # Use Twitter niches as LinkedIn keywords
        keywords = config.TWITTER_VIRAL.get('niches', ['AI', 'SaaS', 'Tech'])
    
    if viral_threshold is None:
        viral_threshold = config.LINKEDIN_VIRAL['viral_threshold']
    
    # Load existing viral posts
    all_viral_posts = load_json(config.VIRAL_POSTS_FILE)
    
    stats = {
        'total_found': 0,
        'viral_posts': 0,
        'new_posts': 0,
        'by_keyword': {}
    }
    
    for keyword in keywords:
        log_info(f"Searching LinkedIn for: {keyword}")
        
        # Search posts by keyword
        search_response = make_api_request(
            config.LINKEDIN_ENDPOINTS['search_posts'],
            params={'keyword': keyword, 'page': 1},
            method='GET'
        )
        
        if not search_response or not search_response.get('success'):
            log_error(f"LinkedIn search failed for keyword: {keyword}")
            continue
        
        posts_data = search_response.get('data', [])
        stats['total_found'] += len(posts_data)
        
        keyword_viral_count = 0
        
        for post in posts_data:
            # Extract post data
            post_likes = post.get('numLikes', post.get('likes', 0))
            author_followers = post.get('author', {}).get('followersCount', 1)  # Avoid division by zero
            
            # Calculate viral score
            if author_followers > 0:
                viral_score = calculate_viral_score(post_likes, author_followers)
            else:
                viral_score = 0
            
            # Filter by viral threshold
            if viral_score < viral_threshold:
                continue
            
            keyword_viral_count += 1
            stats['viral_posts'] += 1
            
            post_data = {
                'platform': 'linkedin',
                'post_id': post.get('postId', post.get('post_id', '')),
                'author': post.get('author', {}).get('name', post.get('authorName', 'Unknown')),
                'author_url': post.get('author', {}).get('url', ''),
                'author_followers': author_followers,
                'text': post.get('text', post.get('commentary', ''))[:500],
                'likes': post_likes,
                'comments': post.get('numComments', post.get('comments', 0)),
                'shares': post.get('numShares', post.get('shares', 0)),
                'viral_score': round(viral_score, 2),
                'url': post.get('url', ''),
                'posted_at': post.get('postedAt', post.get('posted_at', '')),
                'discovered_at': get_current_timestamp(),
                'keyword': keyword
            }
            
            # Add new viral posts (avoid duplicates by post_id)
            existing_ids = {
                p.get('post_id') 
                for p in all_viral_posts 
                if p.get('platform') == 'linkedin'
            }
            
            if post_data['post_id'] not in existing_ids:
                all_viral_posts.append(post_data)
                stats['new_posts'] += 1
        
        stats['by_keyword'][keyword] = keyword_viral_count
        log_info(f"Found {keyword_viral_count} viral LinkedIn posts for '{keyword}'")
    
    # Save updated viral posts
    if save_json(config.VIRAL_POSTS_FILE, all_viral_posts):
        log_info(
            f"LinkedIn viral discovery complete: "
            f"{stats['total_found']} total, "
            f"{stats['viral_posts']} viral (>{viral_threshold}%), "
            f"{stats['new_posts']} new"
        )
    else:
        log_error("Failed to save LinkedIn viral posts")
    
    return stats


def analyze_viral_threshold(influencers: List[str] = None) -> Dict:
    """
    Analyze viral scores to help determine optimal threshold
    
    Args:
        influencers: List of LinkedIn profile URLs (default from config)
    
    Returns:
        Dict with score distribution analysis
    """
    if influencers is None:
        influencers = config.LINKEDIN_VIRAL['target_influencers']
    
    if not influencers:
        return {}
    
    all_scores = []
    
    for influencer_url in influencers:
        posts = fetch_influencer_posts(influencer_url, 10)
        scores = [post['viral_score'] for post in posts]
        all_scores.extend(scores)
    
    if not all_scores:
        return {}
    
    all_scores.sort(reverse=True)
    
    analysis = {
        'total_posts': len(all_scores),
        'max_score': max(all_scores),
        'min_score': min(all_scores),
        'avg_score': sum(all_scores) / len(all_scores),
        'top_10_percent': all_scores[:max(1, len(all_scores) // 10)],
        'scores': all_scores
    }
    
    log_info(f"Viral score analysis: avg={analysis['avg_score']:.2f}%, max={analysis['max_score']:.2f}%")
    
    return analysis


if __name__ == '__main__':
    # Test LinkedIn viral discovery
    print("Testing LinkedIn viral discovery...")
    
    # Example: Analyze scores to find good threshold
    # analysis = analyze_viral_threshold()
    # print(f"Score analysis: {analysis}")
    
    # Discover viral posts
    stats = discover_viral_linkedin_posts()
    print(f"Stats: {stats}")

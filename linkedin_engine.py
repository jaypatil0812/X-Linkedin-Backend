"""
GrowthOS LinkedIn Engine - Viral Content Discovery
==================================================
Standalone LinkedIn viral content discovery system.
Automatically resolves LinkedIn profile URLs to URNs and fetches viral content.
"""

import requests
import json
import os
from datetime import datetime
import linkedin_config as config


def extract_username(linkedin_url):
    """Extract username from LinkedIn URL."""
    url = linkedin_url.rstrip('/')
    if '/in/' in url:
        username = url.split('/in/')[-1].split('?')[0].split('/')[0]
        return username
    return None


def get_linkedin_urn(profile_url):
    """
    Resolve LinkedIn profile URL to URN using /api/v1/user/profile endpoint.
    
    Args:
        profile_url (str): Full LinkedIn profile URL
    
    Returns:
        str: LinkedIn URN or None
    """
    username = extract_username(profile_url)
    if not username:
        print(f"[!] Could not extract username from: {profile_url}")
        return None
    
    print(f"[-] Resolving URN for: {username}")
    
    headers = {
        "x-rapidapi-host": config.API_ENDPOINTS["host"],
        "x-rapidapi-key": config.RAPIDAPI_KEY
    }
    
    try:
        response = requests.get(
            config.API_ENDPOINTS["user_profile_url"],
            headers=headers,
            params={"username": username}
        )
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get('success') and data.get('data'):
                profile = data['data']
                
                # Extract URN - try multiple field names
                urn = (profile.get('urn') or 
                       profile.get('id') or
                       profile.get('entityUrn') or
                       profile.get('profile_urn'))
                
                if urn:
                    # Clean URN
                    urn_str = str(urn)
                    if 'urn:li:fsd_profile:' in urn_str:
                        urn_str = urn_str.split('urn:li:fsd_profile:')[-1]
                    elif 'urn:li:member:' in urn_str:
                        urn_str = urn_str.split('urn:li:member:')[-1]
                    
                    print(f"[+] Found URN: {urn_str[:30]}...")
                    return urn_str
        else:
            print(f"[!] API returned status {response.status_code}")
            
    except Exception as e:
        print(f"[!] Error resolving URN: {e}")
    
    return None


def get_follower_count(username):
    """
    Get follower count for a profile.
    Note: This API might not have a follower endpoint, so we return 0 as fallback.
    """
    # The API doesn't seem to have a separate follower endpoint
    # We'll try to get it from the profile endpoint
    headers = {
        "x-rapidapi-host": config.API_ENDPOINTS["host"],
        "x-rapidapi-key": config.RAPIDAPI_KEY
    }
    
    try:
        response = requests.get(
            config.API_ENDPOINTS["user_profile_url"],
            headers=headers,
            params={"username": username}
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success') and data.get('data'):
                profile = data['data']
                follower_count = profile.get('follower_count', 0) or profile.get('followers', 0) or 0
                return follower_count
    except:
        pass
    
    return 0


def fetch_posts(urn, posts_per_user=5):
    """Fetch recent posts from a LinkedIn user."""
    print(f"[-] Fetching posts for URN: {urn[:30]}...")
    
    headers = {
        "x-rapidapi-host": config.API_ENDPOINTS["host"],
        "x-rapidapi-key": config.RAPIDAPI_KEY
    }
    
    try:
        response = requests.get(
            config.API_ENDPOINTS["user_posts_url"],
            headers=headers,
            params={"urn": urn, "page": "1"}
        )
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get('success') and data.get('data'):
                posts = data['data'][:posts_per_user]
                print(f"[+] Found {len(posts)} posts")
                return posts
        else:
            print(f"[!] API returned status {response.status_code}")
            
    except Exception as e:
        print(f"[!] Error fetching posts: {e}")
    
    return []


def get_post_engagement(post_id):
    """
    Fetch engagement metrics for a specific post using /post/reactions and /post/comments.
    
    Args:
        post_id (str): LinkedIn post ID
    
    Returns:
        dict: {likes, comments}
    """
    headers = {
        "x-rapidapi-host": config.API_ENDPOINTS["host"],
        "x-rapidapi-key": config.RAPIDAPI_KEY
    }
    
    engagement = {'likes': 0, 'comments': 0}
    
    # Get reactions (likes)
    try:
        reactions_resp = requests.get(
            config.API_ENDPOINTS["post_reactions_url"],
            headers=headers,
            params={"post_id": post_id, "page": "1", "type": "all"}
        )
        if reactions_resp.status_code == 200:
            reactions_data = reactions_resp.json()
            if reactions_data.get('success') and reactions_data.get('data'):
                # This gives us first page of reactions (usually 10)
                # For more accuracy, would need to paginate
                engagement['likes'] = len(reactions_data['data'])
    except:
        pass
    
    # Get comments
    try:
        comments_resp = requests.get(
            config.API_ENDPOINTS["post_comments_url"],
            headers=headers,
            params={"post_id": post_id, "page": "1", "sort_order": "relevance", "post_type": "activity"}
        )
        if comments_resp.status_code == 200:
            comments_data = comments_resp.json()
            if comments_data.get('success') and comments_data.get('data'):
                engagement['comments'] = len(comments_data['data'])
    except:
        pass
    
    return engagement


def parse_and_filter_posts(posts, profile_url, follower_count, min_viral_score=0.0):
    """Parse posts and filter by viral score."""
    username = extract_username(profile_url)
    viral_posts = []
    
    for post in posts:
        try:
            text = post.get('text', '') or post.get('title', '') or post.get('content', '')
            post_id = post.get('id', '')
            
            # Try to get engagement from post object first
            num_likes = (post.get('numLikes', 0) or post.get('num_likes', 0) or 
                        post.get('likes', 0) or post.get('numAppreciation', 0) or 0)
            num_comments = (post.get('numComments', 0) or post.get('num_comments', 0) or 
                           post.get('comments', 0) or 0)
            
            # If post doesn't have engagement, fetch it
            if num_likes == 0 and post_id:
                print(f"  [*] Fetching engagement for post {post_id[:20]}...")
                engagement = get_post_engagement(post_id)
                num_likes = engagement['likes']
                num_comments = engagement['comments']
            
            post_url = post.get('url', '') or post.get('postUrl', '') or post.get('link', '')
            posted_date = post.get('postedDate', '') or post.get('posted_date', '')
            
            # Calculate viral score
            viral_score = 0.0
            if follower_count > 0:
                viral_score = (num_likes / follower_count) * 100
            
            # Apply filter
            if viral_score < min_viral_score and min_viral_score > 0:
                continue
            
            post_data = {
                'text': text,
                'likes': num_likes,
                'replies': num_comments,
                'retweets': 0,
                'author': username,
                'author_name': username,
                'author_followers': follower_count,
                'viral_score': round(viral_score, 2),
                'url': post_url,
                'posted_date': posted_date,
                'post_id': post_id
            }
            
            viral_posts.append(post_data)
            
            if follower_count > 0:
                print(f"  [+] Post: {num_likes} likes / {follower_count:,} followers -> {viral_score:.2f}%")
            else:
                print(f"  [+] Post: {num_likes} likes, {num_comments} comments")
                
        except Exception as e:
            print(f"  [!] Error parsing post: {e}")
            continue
    
    return viral_posts


def save_to_json(posts, profiles_processed):
    """Save LinkedIn posts to JSON file."""
    os.makedirs("data", exist_ok=True)
    
    current_date = datetime.now().strftime("%Y-%m-%d")
    filename = f"data/linkedin_viral_{current_date}.json"
    
    output_data = {
        'metadata': {
            'date_fetched': datetime.now().isoformat(),
            'profiles_fetched': profiles_processed,
            'total_posts': len(posts),
            'min_viral_score': config.LINKEDIN_PARAMS.get('min_viral_score', 0.0)
        },
        'posts': posts
    }
    
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            existing_data = json.load(f)
        
        existing_data['posts'].extend(posts)
        existing_data['metadata']['total_posts'] = len(existing_data['posts'])
        existing_data['metadata']['profiles_fetched'] = list(set(
            existing_data['metadata'].get('profiles_fetched', []) + profiles_processed
        ))
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(existing_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n[SAVED] Appended to: {filename}")
    else:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n[SAVED] Created: {filename}")


def main():
    """Main execution."""
    print("\n" + "="*70)
    print("GrowthOS LinkedIn Engine - Viral Content Discovery")
    print("="*70)
    
    target_profiles = config.LINKEDIN_TARGETS
    min_viral_score = config.LINKEDIN_PARAMS.get('min_viral_score', 0.0)
    posts_per_user = config.LINKEDIN_PARAMS.get('posts_per_user', 5)
    
    print(f"\n [*] Starting LinkedIn Engine...")
    print(f" [*] Target Profiles: {len(target_profiles)}")
    print(f" [*] Posts per profile: {posts_per_user}")
    print(f" [*] Viral Score Threshold: {min_viral_score}%")
    print("="*70 + "\n")
    
    all_viral_posts = []
    profiles_processed = []
    
    for profile_url in target_profiles:
        print(f"\n{'='*70}")
        print(f"Processing: {profile_url}")
        print("="*70)
        
        # Resolve URL to URN
        urn = get_linkedin_urn(profile_url)
        if not urn:
            print(f"[!] Could not resolve URN - skipping")
            continue
        
        # Get follower count
        username = extract_username(profile_url)
        follower_count = get_follower_count(username)
        if follower_count > 0:
            print(f"[-] Follower count: {follower_count:,}")
        
        # Fetch posts
        posts = fetch_posts(urn, posts_per_user)
        if not posts:
            print(f"[!] No posts retrieved")
            continue
        
        # Parse and filter
        print(f"[-] Processing posts...")
        viral_posts = parse_and_filter_posts(posts, profile_url, follower_count, min_viral_score)
        
        if viral_posts:
            all_viral_posts.extend(viral_posts)
            profiles_processed.append(profile_url)
            print(f"\n[+] Saved {len(viral_posts)}/{len(posts)} posts")
        else:
            print(f"\n[!] No posts met criteria")
    
    # Save results
    if all_viral_posts:
        save_to_json(all_viral_posts, profiles_processed)
        
        print("\n" + "="*70)
        print("EXECUTION SUMMARY")
        print("="*70)
        print(f" Profiles Processed: {len(profiles_processed)}")
        print(f" Total Posts Saved: {len(all_viral_posts)}")
        print(f" Storage: data/linkedin_viral_{datetime.now().strftime('%Y-%m-%d')}.json")
        print("="*70 + "\n")
    else:
        print("\n[!] No posts found\n")


if __name__ == "__main__":
    main()

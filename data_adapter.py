"""
Helixar Dashboard - Data Adapter
=================================
Connects real Twitter and LinkedIn data to the dashboard.
"""

import json
import pandas as pd
import glob
import os
from datetime import datetime, timedelta


def load_latest_file(pattern):
    """
    Load the most recent file matching the given pattern.
    
    Args:
        pattern (str): Glob pattern (e.g., 'data/twitter_user_*.json')
    
    Returns:
        dict: Loaded JSON data or empty dict if no file exists
    """
    files = glob.glob(pattern)
    
    if not files:
        return {}
    
    # Sort by modification time, get most recent
    latest_file = max(files, key=os.path.getmtime)
    
    try:
        with open(latest_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data
    except Exception as e:
        print(f"Error loading {latest_file}: {e}")
        return {}


def load_twitter_data(username='vedant'):
    """
    Load Twitter data for the specified user.
    
    Args:
        username (str): Twitter username (default: 'vedant')
    
    Returns:
        dict: Twitter data or empty dict if file doesn't exist
    """
    filename = f'data/twitter_user_{username}.json'
    
    if not os.path.exists(filename):
        return {}
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading {filename}: {e}")
        return {}


def load_linkedin_data(username='vedant'):
    """
    Load LinkedIn data for the specified user.
    
    Args:
        username (str): LinkedIn username/identifier (default: 'vedant')
    
    Returns:
        dict: LinkedIn data or empty dict if file doesn't exist
    """
    filename = f'data/linkedin_user_{username}.json'
    
    if not os.path.exists(filename):
        return {}
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading {filename}: {e}")
        return {}


def calculate_virality_score(engagement):
    """
    Calculate Virality Score on a 0-100 scale based on engagement.
    
    Args:
        engagement (int): Total engagement (likes + retweets/comments + shares)
    
    Returns:
        int: Virality score from 0 to 100
    """
    # Formula: min(100, (Engagement / 100) * 10)
    # This gives 1 point per 10 engagements, capped at 100
    score = min(100, int((engagement / 100) * 10))
    return score


def calculate_grade(virality_score):
    """
    Calculate Helixar Grade based on virality score.
    
    Args:
        virality_score (int): Virality score (0-100)
    
    Returns:
        str: Grade (S, A, B, or C)
    """
    if virality_score > 80:
        return 'S'
    elif virality_score > 50:
        return 'A'
    elif virality_score > 20:
        return 'B'
    else:
        return 'C'


def process_pulse_data(twitter_data, linkedin_data):
    """
    Process Twitter and LinkedIn data into pulse chart format.
    
    Args:
        twitter_data (dict): Twitter viral JSON
        linkedin_data (dict): LinkedIn viral JSON
    
    Returns:
        pd.DataFrame: Pulse data with columns [Date, Platform, Impressions, Engagement]
    """
    pulse_rows = []
    
    # Process Twitter data
    if twitter_data.get('posts'):
        twitter_posts = twitter_data['posts']
        
        # Group by date
        for post in twitter_posts:
            # Extract date from created_at (e.g., "Sun Jan 18 14:43:03 +0000 2026")
            try:
                created_at = post.get('created_at')
                if created_at:
                    # Parse Twitter date format
                    dt = datetime.strptime(created_at, '%a %b %d %H:%M:%S +0000 %Y')
                    date_str = dt.strftime('%Y-%m-%d')
                else:
                    date_str = datetime.now().strftime('%Y-%m-%d')
            except ValueError:
                date_str = datetime.now().strftime('%Y-%m-%d')
            
            # For Twitter: Engagement = Likes + Retweets + Replies
            likes = post.get('likes', 0)
            engagement = likes + post.get('retweets', 0) + post.get('replies', 0)
            impressions = post.get('views', 0) if post.get('views') else likes * 10
            
            # Filter ads here too for consistency
            if likes > 500:
                continue
                
            pulse_rows.append({
                'Date': date_str,
                'Platform': 'Twitter',
                'Impressions': impressions,
                'Engagement': engagement
            })
    
    # Process LinkedIn data
    if linkedin_data.get('posts'):
        linkedin_posts = linkedin_data['posts']
        
        for post in linkedin_posts:
            # LinkedIn date is relative or not standard in this file, defaulting to today for fresh fetch
            # In a real scenario, we would parse 'postedAt' or similar if available
            date_str = datetime.now().strftime('%Y-%m-%d')
            
            # For LinkedIn: Engagement = Likes + Comments
            # Use fixed variable names
            activity = post.get('activity', {})
            likes = (activity.get('num_likes', 0) or post.get('num_likes', 0) or post.get('likes', 0))
            comments = (activity.get('num_comments', 0) or post.get('num_comments', 0) or post.get('replies', 0))
            shares = (activity.get('num_shares', 0) or post.get('num_shares', 0) or post.get('reposts', 0))

            engagement = likes + comments + shares
            impressions = likes * 8  # Estimate impressions from likes
            
            pulse_rows.append({
                'Date': date_str,
                'Platform': 'LinkedIn',
                'Impressions': impressions,
                'Engagement': engagement
            })
    
    # If we have data, create DataFrame and aggregate by date/platform
    if pulse_rows:
        df = pd.DataFrame(pulse_rows)
        # Group by Date and Platform, sum the metrics
        df = df.groupby(['Date', 'Platform'], as_index=False).agg({
            'Impressions': 'sum',
            'Engagement': 'sum'
        })
        
        # Expand to 28 days for better visualization
        expanded_rows = []
        for day in range(28):
            date = datetime.now() - timedelta(days=27-day)
            date_str = date.strftime('%Y-%m-%d')
            
            for platform in ['Twitter', 'LinkedIn']:
                # Lookup data for this specific date
                existing = df[(df['Date'] == date_str) & (df['Platform'] == platform)]
                
                if not existing.empty:
                    impressions = existing.iloc[0]['Impressions']
                    engagement = existing.iloc[0]['Engagement']
                else:
                    impressions = 0
                    engagement = 0
                
                expanded_rows.append({
                    'Date': date_str,
                    'Platform': platform,
                    'Impressions': int(impressions),
                    'Engagement': int(engagement)
                })
        
        return pd.DataFrame(expanded_rows)
    
    # Return empty DataFrame with correct structure
    return pd.DataFrame(columns=['Date', 'Platform', 'Impressions', 'Engagement'])


def extract_topics_from_posts(feed_items):
    """
    Extract topics from posts using keyword matching.
    
    Args:
        feed_items (list): List of feed items with content
    
    Returns:
        list: Topics with name, score, volume, and sentiment
    """
    # Define keyword categories
    topic_keywords = {
        'AI': ['ai', 'artificial intelligence', 'machine learning', 'ml', 'gpt', 'llm', 'neural', 'deep learning'],
        'Tech': ['code', 'programming', 'developer', 'software', 'tech', 'engineering', 'app', 'web'],
        'Business': ['startup', 'founder', 'growth', 'scaling', 'business', 'revenue', 'product'],
        'Design': ['design', 'ui', 'ux', 'figma', 'interface', 'user experience'],
        'Marketing': ['marketing', 'seo', 'content', 'branding', 'social media', 'campaign'],
        'Productivity': ['productivity', 'workflow', 'automation', 'efficiency', 'tools', 'tips']
    }
    
    topics = {}
    
    # Analyze each post
    for item in feed_items:
        content = item.get('snippet', '').lower()  # Use 'snippet' instead of 'content'
        engagement = item.get('engagement', 0)
        virality = item.get('viralityScore', 0)  # Use camelCase key
        
        # Check for keyword matches
        for topic_name, keywords in topic_keywords.items():
            for keyword in keywords:
                if keyword in content:
                    if topic_name not in topics:
                        topics[topic_name] = {
                            'name': topic_name,
                            'total_engagement': 0,
                            'total_virality': 0,
                            'count': 0
                        }
                    topics[topic_name]['total_engagement'] += engagement
                    topics[topic_name]['total_virality'] += virality
                    topics[topic_name]['count'] += 1
                    break  # Only count once per topic per post
    
    # Transform to final format
    result = []
    for topic_name, data in topics.items():
        avg_engagement = data['total_engagement'] / data['count'] if data['count'] > 0 else 0
        avg_virality = data['total_virality'] / data['count'] if data['count'] > 0 else 0
        
        result.append({
            'name': topic_name,
            'score': min(100, int(avg_virality)),  # Use virality as score
            'volume': data['count'],
            'sentiment': 'positive' if avg_engagement > 50 else 'neutral'
        })
    
    # Sort by score descending
    result.sort(key=lambda x: x['score'], reverse=True)
    return result


def process_feed(twitter_data, linkedin_data):
    """
    Process posts into strategy feed format with virality scores.
    
    Args:
        twitter_data (dict): Twitter viral JSON
        linkedin_data (dict): LinkedIn viral JSON
    
    Returns:
        list: Recent feed with virality scores and grade assignments
    """
    feed_items = []
    
    # Process Twitter posts
    if twitter_data.get('posts'):
        for post in twitter_data['posts']:  # Take all posts
            likes = post.get('likes', 0)
            retweets = post.get('retweets', 0)
            replies = post.get('replies', 0)
            
            # Calculate engagement and virality score
            engagement = likes + retweets + replies
            virality_score = calculate_virality_score(engagement)
            grade = calculate_grade(virality_score)
            
            # Calculate engagement rate
            impressions = post.get('views', 0) if post.get('views') else likes * 10
            engagement_rate = round((engagement / impressions * 100), 2) if impressions > 0 else 0
            
            # Heuristic to filter out ads/promoted tweets for small accounts
            # If a post has > 500 likes but user has < 1000 followers, it's likely an ad
            if likes > 500:
                continue

            feed_items.append({
                'platform': 'twitter',
                'snippet': post.get('text', 'No content')[:100],  # Limit to 100 chars as 'snippet'
                'fullText': post.get('text', 'No content'),  # Full text for modal
                'url': f"https://twitter.com/{twitter_data['user']['username']}/status/{post['id']}" if twitter_data.get('user') else '#',
                'date': 'Recently',
                'likes': int(likes),
                'comments': int(replies),
                'shares': int(retweets),
                'engagement': engagement,
                'viralityScore': virality_score,  # camelCase
                'engagementRate': engagement_rate,  # camelCase
                'impressions': impressions,
                'grade': grade
            })
    
    # Process LinkedIn posts
    if linkedin_data.get('posts'):
        for post in linkedin_data['posts']:  # Take all posts
            # LinkedIn fresh-linkedin-scraper-api stores metrics in 'activity' field
            activity = post.get('activity', {})
            
            # Extract metrics from activity field (new API structure)
            likes = (activity.get('num_likes', 0) or
                    post.get('totalReactionCount', 0) or  # Fallback
                    post.get('num_likes', 0) or post.get('likes', 0))
            
            comments = (activity.get('num_comments', 0) or
                       post.get('commentsCount', 0) or  # Fallback
                       post.get('num_comments', 0) or post.get('replies', 0))
            
            shares = (activity.get('num_shares', 0) or
                     post.get('repostsCount', 0) or  # Fallback
                     post.get('num_shares', 0) or post.get('reposts', 0))
            
            # Calculate engagement and virality score
            engagement = likes + comments + shares
            virality_score = calculate_virality_score(engagement)
            grade = calculate_grade(virality_score)
            
            # Calculate engagement rate
            engagement = likes + comments + shares
            virality_score = calculate_virality_score(engagement)
            grade = calculate_grade(virality_score)
            
            # Calculate engagement rate
            impressions = likes * 8  # Estimate impressions
            engagement_rate = round((engagement / impressions * 100), 2) if impressions > 0 else 0
            
            feed_items.append({
                'platform': 'linkedin',
                'snippet': post.get('text', 'No content')[:100],
                'fullText': post.get('text', 'No content'),
                'url': post.get('url') or f"https://www.linkedin.com/feed/update/{post.get('urn', '')}",
                'date': 'Recently',
                'likes': int(likes),
                'comments': int(comments),
                'shares': int(shares),
                'engagement': engagement,
                'viralityScore': virality_score,  # camelCase
                'engagementRate': engagement_rate,  # camelCase
                'impressions': impressions,
                'grade': grade
            })
    
    # Sort by virality score (highest first), return all posts
    feed_items.sort(key=lambda x: x['viralityScore'], reverse=True)
    return feed_items  # Return all posts instead of limiting to 20


def get_dashboard_data(twitter_user=None, linkedin_user=None):
    """
    Load real data from Twitter and LinkedIn user engines.
    
    Args:
        twitter_user (str): Twitter username to load data for (default: 'vedantbuilds')
        linkedin_user (str): LinkedIn username/identifier to load data for (default: 'vedantswami')
    
    Returns:
        dict: Dashboard data structure {user, pulse_data, recent_feed, metrics}
    """
    # Default to vedant's data if not specified
    if twitter_user is None:
        twitter_user = 'vedantbuilds'
    if linkedin_user is None:
        linkedin_user = 'vedantswami'
    
    # Load latest data files
    twitter_data = load_twitter_data(twitter_user)
    linkedin_data = load_linkedin_data(linkedin_user)
    
    # User Stats
    total_audience = 0
    user_name = 'User'
    
    # Get user info from Twitter
    if twitter_data.get('user'):
        user_name = twitter_data['user'].get('name', 'User')
        total_audience += twitter_data['user'].get('followers', 0)
    
    # Get user info from LinkedIn
    if linkedin_data.get('user'):
        total_audience += linkedin_data['user'].get('followers', 0)
    
    user = {
        'name': user_name,
        'total_audience': total_audience,
        'profile_pic': 'https://placehold.co/100'
    }
    
    # Process pulse data
    pulse_data = process_pulse_data(twitter_data, linkedin_data)
    
    # Process feed
    recent_feed = process_feed(twitter_data, linkedin_data)
    
    # Calculate aggregated metrics
    total_impressions = int(pulse_data['Impressions'].sum()) if not pulse_data.empty else 0
    total_engagement = int(pulse_data['Engagement'].sum()) if not pulse_data.empty else 0
    
    # Calculate sum of likes and comments from feed items
    total_likes = sum(item['likes'] for item in recent_feed)
    total_comments = sum(item['comments'] for item in recent_feed)
    
    # Determine top platform
    if not pulse_data.empty:
        platform_totals = pulse_data.groupby('Platform')['Impressions'].sum()
        top_platform = platform_totals.idxmax() if not platform_totals.empty else 'Twitter'
    else:
        top_platform = 'Twitter'
    
    # Count posts
    post_count = len(twitter_data.get('posts', [])) + len(linkedin_data.get('posts', []))
    
    metrics = {
        'total_impressions': total_impressions,
        'total_engagement': total_engagement,
        'total_likes': total_likes,
        'total_comments': total_comments,
        'top_platform': top_platform,
        'post_freq': post_count
    }
    
    # Extract topics from posts using keyword matching
    topics = extract_topics_from_posts(recent_feed)
    
    # Get current timestamp
    last_synced = datetime.now().isoformat()
    
    return {
        'user': user,
        'pulse_data': pulse_data,
        'recent_feed': recent_feed,
        'metrics': metrics,
        'topics': topics,  # Add real topics from analysis
        'last_synced': last_synced  # Add timestamp for data freshness
    }


if __name__ == "__main__":
    # Test the data adapter
    data = get_dashboard_data()
    print("User:", data['user'])
    print("\nPulse Data Shape:", data['pulse_data'].shape)
    print("\nMetrics:", data['metrics'])
    print("\nRecent Feed Count:", len(data['recent_feed']))

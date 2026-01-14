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
            # Extract date (use posted_date if available, otherwise use current date)
            date_str = datetime.now().strftime('%Y-%m-%d')
            
            # For Twitter: Engagement = Likes + Retweets
            engagement = post.get('likes', 0) + post.get('retweets', 0)
            impressions = post.get('likes', 0) * 10  # Estimate impressions from likes
            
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
            date_str = datetime.now().strftime('%Y-%m-%d')
            
            # For LinkedIn: Engagement = Likes + Comments
            engagement = post.get('likes', 0) + post.get('replies', 0)
            impressions = post.get('likes', 0) * 8  # Estimate impressions from likes
            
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
                # Use real data if available, otherwise use small random values
                existing = df[(df['Date'] == datetime.now().strftime('%Y-%m-%d')) & (df['Platform'] == platform)]
                
                if not existing.empty:
                    impressions = existing.iloc[0]['Impressions']
                    engagement = existing.iloc[0]['Engagement']
                else:
                    impressions = 0
                    engagement = 0
                
                expanded_rows.append({
                    'Date': date_str,
                    'Platform': platform,
                    'Impressions': impressions,
                    'Engagement': engagement
                })
        
        return pd.DataFrame(expanded_rows)
    
    # Return empty DataFrame with correct structure
    return pd.DataFrame(columns=['Date', 'Platform', 'Impressions', 'Engagement'])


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
            
            feed_items.append({
                'platform': 'twitter',
                'content': post.get('text', 'No content')[:200],
                'date': 'Recently',
                'likes': likes,
                'comments': replies,
                'shares': retweets,
                'engagement': engagement,
                'virality_score': virality_score,
                'impressions': post.get('views', 0) if post.get('views') else likes * 10,  # Use views if available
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
            
            feed_items.append({
                'platform': 'linkedin',
                'content': post.get('text', post.get('content', 'No content'))[:200],
                'date': 'Recently',
                'likes': likes,
                'comments': comments,
                'shares': shares,
                'engagement': engagement,
                'virality_score': virality_score,
                'impressions': likes * 8,  # Estimate impressions
                'grade': grade
            })
    
    # Sort by virality score (highest first), return top 20
    feed_items.sort(key=lambda x: x['virality_score'], reverse=True)
    return feed_items[:20]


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
        'top_platform': top_platform,
        'post_freq': post_count
    }
    
    return {
        'user': user,
        'pulse_data': pulse_data,
        'recent_feed': recent_feed,
        'metrics': metrics
    }


if __name__ == "__main__":
    # Test the data adapter
    data = get_dashboard_data()
    print("User:", data['user'])
    print("\nPulse Data Shape:", data['pulse_data'].shape)
    print("\nMetrics:", data['metrics'])
    print("\nRecent Feed Count:", len(data['recent_feed']))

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


def load_twitter_data():
    """Load Twitter data for vedantbuilds."""
    filename = 'data/twitter_user_vedant.json'
    
    if not os.path.exists(filename):
        return {}
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading {filename}: {e}")
        return {}


def load_linkedin_data():
    """Load LinkedIn data for vedantswami."""
    filename = 'data/linkedin_user_vedant.json'
    
    if not os.path.exists(filename):
        return {}
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading {filename}: {e}")
        return {}


def calculate_grade(engagement):
    """
    Calculate Helixar Grade based on engagement.
    
    Args:
        engagement (int): Total engagement (likes + retweets/comments)
    
    Returns:
        str: Grade (S, A, B, or C)
    """
    if engagement > 1000:
        return 'S'
    elif engagement > 500:
        return 'A'
    elif engagement > 100:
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
    Process posts into strategy feed format.
    
    Args:
        twitter_data (dict): Twitter viral JSON
        linkedin_data (dict): LinkedIn viral JSON
    
    Returns:
        list: Recent feed with grade assignments
    """
    feed_items = []
    
    # Process Twitter posts
    if twitter_data.get('posts'):
        for post in twitter_data['posts'][:10]:  # Take up to 10 posts
            engagement = post.get('likes', 0) + post.get('retweets', 0)
            impressions = post.get('likes', 0) * 10  # Estimate
            
            feed_items.append({
                'platform': 'twitter',
                'content': post.get('text', 'No content')[:150],
                'date': 'Recently',
                'impressions': impressions,
                'grade': calculate_grade(engagement)
            })
    
    # Process LinkedIn posts
    if linkedin_data.get('posts'):
        for post in linkedin_data['posts'][:10]:  # Take up to 10 posts
            engagement = post.get('likes', 0) + post.get('replies', 0)
            impressions = post.get('likes', 0) * 8  # Estimate
            
            feed_items.append({
                'platform': 'linkedin',
                'content': post.get('text', 'No content')[:150],
                'date': 'Recently',
                'impressions': impressions,
                'grade': calculate_grade(engagement)
            })
    
    # Sort by impressions, take top 10
    feed_items.sort(key=lambda x: x['impressions'], reverse=True)
    return feed_items[:10]


def get_dashboard_data():
    """
    Load real data from Twitter and LinkedIn user engines.
    
    Returns:
        dict: Dashboard data structure {user, pulse_data, recent_feed, metrics}
    """
    # Load latest data files
    twitter_data = load_twitter_data()
    linkedin_data = load_linkedin_data()
    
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

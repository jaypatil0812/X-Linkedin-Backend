"""
Helixar Dashboard - Mock Data Layer
===================================
Generates realistic mock data for dashboard prototype.
"""

import pandas as pd
import random
from datetime import datetime, timedelta


def get_mock_dashboard_data():
    """
    Generate mock data for Helixar Dashboard.
    
    Returns:
        dict: {
            'user': dict with user info,
            'pulse_data': DataFrame with 28 days of metrics,
            'recent_feed': list of recent posts,
            'metrics': dict with aggregated metrics
        }
    """
    
    # User Profile Data
    user = {
        'name': 'Alex Creator',
        'total_audience': 245500,
        'profile_pic': 'https://placehold.co/100'
    }
    
    # Generate 28 days of pulse data
    pulse_data_list = []
    start_date = datetime.now() - timedelta(days=27)
    
    for day in range(28):
        current_date = start_date + timedelta(days=day)
        date_str = current_date.strftime('%Y-%m-%d')
        
        # Twitter data for this day
        twitter_impressions = random.randint(35000, 55000)
        twitter_engagement = random.randint(2500, 4500)
        
        pulse_data_list.append({
            'Date': date_str,
            'Platform': 'Twitter',
            'Impressions': twitter_impressions,
            'Engagement': twitter_engagement
        })
        
        # LinkedIn data for this day
        linkedin_impressions = random.randint(28000, 48000)
        linkedin_engagement = random.randint(2000, 3800)
        
        pulse_data_list.append({
            'Date': date_str,
            'Platform': 'LinkedIn',
            'Impressions': linkedin_impressions,
            'Engagement': linkedin_engagement
        })
    
    pulse_data = pd.DataFrame(pulse_data_list)
    
    # Recent Feed (Last 10 posts)
    recent_feed = [
        {
            'platform': 'twitter',
            'content': 'Building in public is the ultimate growth hack. Ship fast, iterate faster. 🚀',
            'date': '2 hours ago',
            'impressions': 12400,
            'grade': 'S'
        },
        {
            'platform': 'linkedin',
            'content': 'The best SaaS founders I know share 3 traits: ruthless prioritization, customer obsession, and...',
            'date': '5 hours ago',
            'impressions': 8750,
            'grade': 'A'
        },
        {
            'platform': 'twitter',
            'content': 'Your MRR growth rate matters more than your total MRR. Focus on the slope, not the number.',
            'date': '1 day ago',
            'impressions': 15200,
            'grade': 'S'
        },
        {
            'platform': 'linkedin',
            'content': 'Just analyzed 100+ SaaS landing pages. Here are the 5 elements every high-converting page has:',
            'date': '1 day ago',
            'impressions': 11300,
            'grade': 'A'
        },
        {
            'platform': 'twitter',
            'content': 'Stop selling features. Start selling outcomes. Your customers buy transformation, not tools.',
            'date': '2 days ago',
            'impressions': 9800,
            'grade': 'A'
        },
        {
            'platform': 'linkedin',
            'content': 'The creator economy is eating traditional employment. Here\'s what I learned building a 7-figure...',
            'date': '2 days ago',
            'impressions': 13600,
            'grade': 'S'
        },
        {
            'platform': 'twitter',
            'content': 'Unpopular opinion: Your first 1000 followers are worth more than your next 10,000.',
            'date': '3 days ago',
            'impressions': 7200,
            'grade': 'B'
        },
        {
            'platform': 'linkedin',
            'content': 'I spent $50K on content in 2024. Here\'s the ROI breakdown and what I\'d do differently:',
            'date': '3 days ago',
            'impressions': 10500,
            'grade': 'A'
        },
        {
            'platform': 'twitter',
            'content': 'Your unfair advantage isn\'t your product. It\'s your distribution. Master one channel first.',
            'date': '4 days ago',
            'impressions': 8900,
            'grade': 'A'
        },
        {
            'platform': 'linkedin',
            'content': 'The biggest lie in SaaS: "We need more features to compete." No. You need better positioning.',
            'date': '4 days ago',
            'impressions': 6700,
            'grade': 'B'
        }
    ]
    
    # Aggregated Metrics
    total_impressions = pulse_data['Impressions'].sum()
    total_engagement = pulse_data['Engagement'].sum()
    
    # Determine top platform
    platform_totals = pulse_data.groupby('Platform')['Impressions'].sum()
    top_platform = platform_totals.idxmax()
    
    metrics = {
        'total_impressions': total_impressions,
        'total_engagement': total_engagement,
        'top_platform': top_platform,
        'post_freq': 24  # Posts in last 28 days
    }
    
    return {
        'user': user,
        'pulse_data': pulse_data,
        'recent_feed': recent_feed,
        'metrics': metrics
    }


if __name__ == "__main__":
    # Test the mock data generation
    data = get_mock_dashboard_data()
    print("User:", data['user'])
    print("\nPulse Data Shape:", data['pulse_data'].shape)
    print("\nSample Pulse Data:")
    print(data['pulse_data'].head(4))
    print("\nMetrics:", data['metrics'])
    print("\nRecent Feed Count:", len(data['recent_feed']))

"""
GrowthOS Data Engine - Unified Insights Viewer
==============================================
Generates a combined report from Twitter AND LinkedIn viral content.
"""

import os
import json
from datetime import datetime


def find_data_files():
    """
    Scan the data/ folder and find both Twitter and LinkedIn JSON files.
    
    Returns:
        dict: Dictionary with 'twitter' and 'linkedin' file paths
    """
    data_dir = "data"
    
    # Check if data directory exists
    if not os.path.exists(data_dir):
        print(f"[!] Error: {data_dir}/ folder not found")
        return {'twitter': None, 'linkedin': None}
    
    # Get all JSON files
    all_files = [f for f in os.listdir(data_dir) if f.endswith('.json')]
    
    # Separate Twitter and LinkedIn files
    twitter_files = [f for f in all_files if f.startswith('twitter_viral_')]
    linkedin_files = [f for f in all_files if f.startswith('linkedin_viral_')]
    
    # Get the most recent of each type
    twitter_path = None
    linkedin_path = None
    
    if twitter_files:
        twitter_paths = [os.path.join(data_dir, f) for f in twitter_files]
        twitter_path = max(twitter_paths, key=os.path.getmtime)
        print(f"[OK] Found Twitter data: {os.path.basename(twitter_path)}")
    else:
        print("[!] No Twitter data files found")
    
    if linkedin_files:
        linkedin_paths = [os.path.join(data_dir, f) for f in linkedin_files]
        linkedin_path = max(linkedin_paths, key=os.path.getmtime)
        print(f"[OK] Found LinkedIn data: {os.path.basename(linkedin_path)}")
    else:
        print("[!] No LinkedIn data files found")
    
    return {'twitter': twitter_path, 'linkedin': linkedin_path}


def load_data(file_path):
    """
    Load JSON data from a file.
    
    Args:
        file_path (str): Path to JSON file
    
    Returns:
        dict: Parsed JSON data or None if error
    """
    if not file_path or not os.path.exists(file_path):
        return None
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"[!] Error loading {file_path}: {e}")
        return None


def format_content_item(item, source, index):
    """
    Format a single content item (tweet or LinkedIn post) for the report.
    
    Args:
        item (dict): Content item data
        source (str): 'TWITTER' or 'LINKEDIN'
        index (int): Item number
    
    Returns:
        list: Lines of Markdown text
    """
    lines = []
    
    author = item.get('author', 'unknown')
    author_name = item.get('author_name', 'Unknown')
    likes = item.get('likes', 0)
    retweets = item.get('retweets', 0)
    replies = item.get('replies', 0)
    author_followers = item.get('author_followers', 0)
    viral_score = item.get('viral_score', 0.0)
    text = item.get('text', '')
    url = item.get('url', '')
    
    # Header with source label
    lines.append(f"## {index}. [{source}] @{author}")
    lines.append("")
    
    # Show follower count and viral score if available
    if author_followers > 0:
        lines.append(f"**{author_name}** ({author_followers:,} followers)")
        lines.append("")
        lines.append(f"**Engagement**: Likes: {likes:,} | Retweets: {retweets:,} | Replies: {replies:,}")
        lines.append("")
        lines.append(f"**Virality Score**: {viral_score}% (likes/followers ratio)")
    else:
        # Fallback for old data without follower count
        lines.append(f"**{author_name}** (Likes: {likes:,} | Retweets: {retweets:,} | Replies: {replies:,})")
    
    lines.append("")
    lines.append(f'"{text}"')
    lines.append("")
    lines.append(f"[View original post]({url})")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    return lines


def generate_unified_report(twitter_data, linkedin_data):
    """
    Generate a unified GrowthOS Report combining Twitter and LinkedIn content.
    
    Args:
        twitter_data (dict): Twitter data from JSON
        linkedin_data (dict): LinkedIn data from JSON
    
    Returns:
        str: Path to the generated report file
    """
    markdown_lines = []
    
    # Main Header
    markdown_lines.append(f"# GrowthOS Viral Content Report")
    markdown_lines.append("")
    markdown_lines.append(f"**Generated**: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}")
    markdown_lines.append("")
    
    # Summary Stats
    twitter_count = len(twitter_data.get('tweets', [])) if twitter_data else 0
    linkedin_count = len(linkedin_data.get('posts', [])) if linkedin_data else 0
    total_count = twitter_count + linkedin_count
    
    markdown_lines.append(f"**Total Viral Content**: {total_count}")
    markdown_lines.append(f"- Twitter: {twitter_count} tweets")
    markdown_lines.append(f"- LinkedIn: {linkedin_count} posts")
    markdown_lines.append("")
    markdown_lines.append("---")
    markdown_lines.append("")
    
    # Section 1: Twitter Blueprints
    if twitter_data and twitter_count > 0:
        markdown_lines.append("# Section 1: Twitter Blueprints")
        markdown_lines.append("")
        
        twitter_metadata = twitter_data.get('metadata', {})
        keyword = twitter_metadata.get('keyword', 'N/A')
        date_fetched = twitter_metadata.get('date_fetched', 'Unknown')
        
        try:
            date_obj = datetime.fromisoformat(date_fetched)
            formatted_date = date_obj.strftime("%B %d, %Y at %I:%M %p")
        except:
            formatted_date = date_fetched
        
        markdown_lines.append(f"**Source**: Twitter Search API")
        markdown_lines.append(f"**Keyword**: `{keyword}`")
        markdown_lines.append(f"**Fetched**: {formatted_date}")
        markdown_lines.append("")
        markdown_lines.append("---")
        markdown_lines.append("")
        
        # Twitter content
        tweets = twitter_data.get('tweets', [])
        for i, tweet in enumerate(tweets, 1):
            tweet_lines = format_content_item(tweet, 'TWITTER', i)
            markdown_lines.extend(tweet_lines)
    else:
        markdown_lines.append("# Section 1: Twitter Blueprints")
        markdown_lines.append("")
        markdown_lines.append("*No Twitter data available*")
        markdown_lines.append("")
        markdown_lines.append("---")
        markdown_lines.append("")
    
    # Section 2: LinkedIn Blueprints
    if linkedin_data and linkedin_count > 0:
        markdown_lines.append("# Section 2: LinkedIn Blueprints")
        markdown_lines.append("")
        
        linkedin_metadata = linkedin_data.get('metadata', {})
        profiles = linkedin_metadata.get('profiles_fetched', [])
        date_fetched = linkedin_metadata.get('date_fetched', 'Unknown')
        
        try:
            date_obj = datetime.fromisoformat(date_fetched)
            formatted_date = date_obj.strftime("%B %d, %Y at %I:%M %p")
        except:
            formatted_date = date_fetched
        
        markdown_lines.append(f"**Source**: LinkedIn Profile API")
        markdown_lines.append(f"**Profiles Monitored**: {', '.join(profiles) if profiles else 'N/A'}")
        markdown_lines.append(f"**Fetched**: {formatted_date}")
        markdown_lines.append("")
        markdown_lines.append("---")
        markdown_lines.append("")
        
        # LinkedIn content
        posts = linkedin_data.get('posts', [])
        for i, post in enumerate(posts, 1):
            post_lines = format_content_item(post, 'LINKEDIN', i)
            markdown_lines.extend(post_lines)
    else:
        markdown_lines.append("# Section 2: LinkedIn Blueprints")
        markdown_lines.append("")
        markdown_lines.append("*No LinkedIn data available*")
        markdown_lines.append("")
        markdown_lines.append("---")
        markdown_lines.append("")
    
    # Footer
    markdown_lines.append(f"*End of Report - {total_count} total pieces of viral content analyzed*")
    
    # Join all lines
    markdown_content = "\n".join(markdown_lines)
    
    # Save to file
    report_path = os.path.join("data", "GrowthOS_Report.md")
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(markdown_content)
    
    return report_path


def main():
    """
    Main execution function.
    """
    print("\n" + "="*70)
    print("GrowthOS Unified Insights Viewer")
    print("="*70 + "\n")
    
    # Find data files
    print("[*] Scanning data/ folder for content files...")
    data_files = find_data_files()
    
    if not data_files['twitter'] and not data_files['linkedin']:
        print("\n[!] No data files found. Run main.py or LinkedIn module first.\n")
        return
    
    print("")
    
    # Load data
    print("[*] Loading data...")
    twitter_data = load_data(data_files['twitter'])
    linkedin_data = load_data(data_files['linkedin'])
    
    # Generate unified report
    print("[*] Generating unified report...")
    try:
        report_path = generate_unified_report(twitter_data, linkedin_data)
        print(f"[OK] Report generated: {report_path}\n")
        
        # Show summary
        twitter_count = len(twitter_data.get('tweets', [])) if twitter_data else 0
        linkedin_count = len(linkedin_data.get('posts', [])) if linkedin_data else 0
        
        print("="*70)
        print(f"Report Summary:")
        print(f"  - Twitter blueprints: {twitter_count}")
        print(f"  - LinkedIn blueprints: {linkedin_count}")
        print(f"  - Total content analyzed: {twitter_count + linkedin_count}")
        print(f"  - Output file: {report_path}")
        print("="*70 + "\n")
        
    except Exception as e:
        print(f"[!] Error generating report: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

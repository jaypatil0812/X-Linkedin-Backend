#!/usr/bin/env python3
"""
GrowthOS Data Engine - Main Orchestrator
Command-line interface for user data ingestion and viral discovery
"""
import sys
import argparse
from typing import List
import config
from modules.fetch_user import fetch_and_save_twitter_user, fetch_and_save_linkedin_user
from modules.fetch_viral_twitter import discover_and_save_viral_tweets, validate_viral_quality
from modules.fetch_viral_linkedin import discover_viral_linkedin_posts
from modules.utils import log_info, log_error


def verify_api_key():
    """Verify RapidAPI key is configured"""
    if not config.RAPIDAPI_KEY or config.RAPIDAPI_KEY == '':
        print("\n❌ ERROR: RapidAPI key not configured!")
        print("Please set RAPIDAPI_KEY in your .env file")
        print("See .env.example for template\n")
        sys.exit(1)


def fetch_user_command(args):
    """Handle fetch-user command"""
    if args.twitter:
        log_info(f"Fetching Twitter user: @{args.twitter}")
        success = fetch_and_save_twitter_user(args.twitter)
        if success:
            print(f"✅ Successfully fetched Twitter user @{args.twitter}")
        else:
            print(f"❌ Failed to fetch Twitter user @{args.twitter}")
            sys.exit(1)
    
    elif args.linkedin:
        log_info(f"Fetching LinkedIn user: {args.linkedin}")
        success = fetch_and_save_linkedin_user(args.linkedin)
        if success:
            print(f"✅ Successfully fetched LinkedIn user")
        else:
            print(f"❌ Failed to fetch LinkedIn user")
            sys.exit(1)
    
    else:
        print("❌ ERROR: Must specify --twitter or --linkedin")
        sys.exit(1)


def discover_viral_command(args):
    """Handle discover-viral command"""
    if args.platform == 'twitter':
        log_info("Starting Twitter viral discovery...")
        
        # Use custom niches if provided, otherwise use config defaults
        niches = args.niches if args.niches else config.TWITTER_VIRAL['niches']
        min_likes = args.min_likes if args.min_likes else config.TWITTER_VIRAL['min_likes']
        
        stats = discover_and_save_viral_tweets(niches, min_likes)
        
        print(f"\n📊 Twitter Viral Discovery Results:")
        print(f"   Total found: {stats['total_found']}")
        print(f"   New posts: {stats['new_posts']}")
        print(f"   By niche:")
        for niche, count in stats['by_niche'].items():
            print(f"      {niche}: {count}")
        
        # Validate quality
        if args.validate:
            print("\n🔍 Running quality validation...")
            is_valid = validate_viral_quality()
            if is_valid:
                print("✅ Quality validation PASSED")
            else:
                print("⚠️  Quality validation FAILED - fewer than 5 posts found")
    
    elif args.platform == 'linkedin':
        log_info("Starting LinkedIn viral discovery...")
        
        stats = discover_viral_linkedin_posts()
        
        print(f"\n📊 LinkedIn Viral Discovery Results:")
        print(f"   Total posts analyzed: {stats['total_found']}")
        print(f"   Viral posts: {stats['viral_posts']}")
        print(f"   New posts: {stats['new_posts']}")
        
        if stats.get('by_keyword'):
            print(f"   By keyword:")
            for keyword, count in stats['by_keyword'].items():
                print(f"      {keyword}: {count}")
    
    else:
        print("❌ ERROR: Platform must be 'twitter' or 'linkedin'")
        sys.exit(1)


def run_all_command(args):
    """Handle run-all command - execute full pipeline"""
    print("🚀 Starting GrowthOS Data Engine - Full Pipeline\n")
    
    # Example users for testing (replace with actual config or args)
    twitter_users = args.twitter_users if args.twitter_users else []
    linkedin_users = args.linkedin_users if args.linkedin_users else []
    
    # Part 1: Fetch User Data
    if twitter_users:
        print("📥 Fetching Twitter users...")
        for username in twitter_users:
            if fetch_and_save_twitter_user(username):
                print(f"   ✅ @{username}")
            else:
                print(f"   ❌ @{username} (failed)")
    
    if linkedin_users:
        print("\n📥 Fetching LinkedIn users...")
        for url in linkedin_users:
            if fetch_and_save_linkedin_user(url):
                print(f"   ✅ {url}")
            else:
                print(f"   ❌ {url} (failed)")
    
    # Part 2: Twitter Viral Discovery
    print("\n🔍 Discovering Twitter viral content...")
    twitter_stats = discover_and_save_viral_tweets()
    print(f"   Found {twitter_stats['total_found']} viral tweets ({twitter_stats['new_posts']} new)")
    
    # Part 3: LinkedIn Viral Discovery
    if config.LINKEDIN_VIRAL['target_influencers']:
        print("\n🔍 Discovering LinkedIn viral content...")
        linkedin_stats = discover_viral_linkedin_posts()
        print(f"   Found {linkedin_stats['viral_posts']} viral posts ({linkedin_stats['new_posts']} new)")
    else:
        print("\n⚠️  No LinkedIn influencers configured - skipping LinkedIn viral discovery")
        print("   Add influencers to config.LINKEDIN_VIRAL['target_influencers']")
    
    print("\n✅ Pipeline complete! Check data/ folder for results.")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='GrowthOS Data Engine - Fetch user data and discover viral content',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Fetch a Twitter user
  python main.py fetch-user --twitter elonmusk
  
  # Fetch a LinkedIn user
  python main.py fetch-user --linkedin https://linkedin.com/in/example
  
  # Discover viral tweets for AI niche
  python main.py discover-viral --platform twitter --niches AI SaaS
  
  # Discover viral LinkedIn posts
  python main.py discover-viral --platform linkedin
  
  # Run full pipeline
  python main.py run-all --twitter-users elonmusk --twitter-users naval
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to run')
    
    # fetch-user command
    fetch_parser = subparsers.add_parser('fetch-user', help='Fetch user profile and posts')
    fetch_parser.add_argument('--twitter', type=str, help='Twitter username (without @)')
    fetch_parser.add_argument('--linkedin', type=str, help='Full LinkedIn profile URL')
    
    # discover-viral command
    discover_parser = subparsers.add_parser('discover-viral', help='Discover viral content')
    discover_parser.add_argument('--platform', type=str, required=True, 
                                 choices=['twitter', 'linkedin'],
                                 help='Platform to search')
    discover_parser.add_argument('--niches', type=str, nargs='+',
                                 help='Niches to search (Twitter only)')
    discover_parser.add_argument('--min-likes', type=int,
                                 help='Minimum likes threshold (Twitter only)')
    discover_parser.add_argument('--validate', action='store_true',
                                 help='Run quality validation (Twitter only)')
    
    # run-all command
    runall_parser = subparsers.add_parser('run-all', help='Run full pipeline')
    runall_parser.add_argument('--twitter-users', type=str, nargs='*',
                               help='Twitter usernames to fetch')
    runall_parser.add_argument('--linkedin-users', type=str, nargs='*',
                               help='LinkedIn profile URLs to fetch')
    
    # Parse arguments
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Verify API key before any operation
    verify_api_key()
    
    # Route to appropriate command handler
    if args.command == 'fetch-user':
        fetch_user_command(args)
    elif args.command == 'discover-viral':
        discover_viral_command(args)
    elif args.command == 'run-all':
        run_all_command(args)


if __name__ == '__main__':
    main()

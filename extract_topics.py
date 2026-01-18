"""
Topic Extraction from Posts
============================
Analyzes post content and extracts relevant topics for the dashboard.
"""

import json
import re
from collections import Counter

def load_posts():
    """Load all posts from both platforms."""
    posts = []
    
    # Load Twitter posts
    try:
        with open('data/twitter_user_vedantbuilds.json', 'r', encoding='utf-8') as f:
            twitter_data = json.load(f)
            for post in twitter_data.get('posts', []):
                posts.append(post.get('text', ''))
    except:
        pass
    
    # Load LinkedIn posts
    try:
        with open('data/linkedin_user_vedantswami.json', 'r', encoding='utf-8') as f:
            linkedin_data = json.load(f)
            for post in linkedin_data.get('posts', []):
                # LinkedIn posts have 'text' field from the API
                text = post.get('text', '')
                if not text:
                    # Some might have 'caption' or 'content'
                    text = post.get('caption', post.get('content', ''))
                posts.append(text)
    except:
        pass
    
    return posts


def extract_topics(posts):
    """
    Extract topics from post content using keyword analysis.
    
    Returns list of topics with scores.
    """
    
    # Define topic keywords - based on startup/founder content
    topic_keywords = {
        'Startup Journey': ['startup', 'founder', 'building', 'launch', 'company', 'venture'],
        'Student Founder': ['student', 'college', 'university', 'classroom', 'exam', 'semester'],
        'Product Development': ['product', 'feature', 'design', 'development', 'build', 'code'],
        'Funding & VC': ['funding', 'investor', 'vc', 'venture capital', 'pitch', 'raise'],
        'Marketing & Growth': ['marketing', 'growth', 'viral', 'linkedin', 'content', 'social'],
        'Mental Health': ['burnout', 'stress', 'balance', 'mental', 'health', 'pressure'],
        'Team & Hiring': ['team', 'co-founder', 'hiring', 'talent', 'culture'],
        'Personal Branding': ['personal brand', 'authenticity', 'story', 'journey', 'sharing'],
        'AI & Technology': ['ai', 'artificial intelligence', 'tech', 'automation', 'ml'],
        'Entrepreneurship': ['entrepreneur', 'business', 'hustle', 'grind', 'success'],
    }
    
    # Count topic matches across all posts
    topic_scores = {topic: 0 for topic in topic_keywords}
    
    for post in posts:
        post_lower = post.lower()
        
        for topic, keywords in topic_keywords.items():
            # Count how many keywords from this topic appear in the post
            matches = sum(1 for keyword in keywords if keyword in post_lower)
            topic_scores[topic] += matches
    
    # Calculate scores (0-100 scale)
    max_score = max(topic_scores.values()) if topic_scores.values() else 1
    
    topics = []
    for topic_name, count in topic_scores.items():
        if count > 0:  # Only include topics found in posts
            score = int((count / max_score) * 100)
            
            # Volume is based on frequency
            volume = int((count / len(posts)) * 100)
            
            # Determine sentiment (for visual purposes)
            # Positive topics
            if topic_name in ['Product Development', 'Marketing & Growth', 'Personal Branding']:
                sentiment = 'positive'
            # Negative/challenging topics
            elif topic_name in ['Mental Health', 'Funding & VC']:
                sentiment = 'negative'
            else:
                sentiment = 'neutral'
            
            topics.append({
                'name': topic_name,
                'score': score,
                'volume': max(20, min(80, volume * 10)),  # Scale volume for bubble size
                'sentiment': sentiment
            })
    
    # Sort by score, return top 6-8
    topics.sort(key=lambda x: x['score'], reverse=True)
    return topics[:8]


if __name__ == '__main__':
    print("\n" + "="*70)
    print("TOPIC EXTRACTION FROM REAL POSTS")
    print("="*70)
    
    posts = load_posts()
    print(f"\nAnalyzing {len(posts)} posts...")
    
    topics = extract_topics(posts)
    
    print(f"\nExtracted {len(topics)} topics:\n")
    for topic in topics:
        print(f"  • {topic['name']}")
        print(f"    Score: {topic['score']}/100 | Volume: {topic['volume']} | Sentiment: {topic['sentiment']}")
    
    # Save topics to JSON for frontend
    with open('extracted_topics.json', 'w') as f:
        json.dump(topics, f, indent=2)
    
    print(f"\n✓ Topics saved to extracted_topics.json")
    print("="*70)

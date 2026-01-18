import requests
import json

try:
    response = requests.get('http://127.0.0.1:5000/api/dashboard/vedantbuilds?linkedin_user=vedantswami')
    data = response.json()
    
    if data['success']:
        feed = data['data']['recent_feed']
        print(f"Total posts: {len(feed)}")
        
        total_comments = 0
        for i, post in enumerate(feed[:5]):
            print(f"Post {i}: {post.get('snippet', '')[:20]}... | Comments: {post.get('comments')} | Type: {type(post.get('comments'))}")
            total_comments += post.get('comments', 0)
            
        print(f"Sample Sum (first 5): {total_comments}")
        
        # Calculate full sum
        full_sum = sum(p.get('comments', 0) for p in feed)
        print(f"Full Feed Comment Sum: {full_sum}")
        
    else:
        print("API Error:", data.get('error'))

except Exception as e:
    print("Request Failed:", e)

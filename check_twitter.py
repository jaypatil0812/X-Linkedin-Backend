import json

with open('data/twitter_user_vedantbuilds.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"User: {data['user']['name']}")
print(f"Followers: {data['user']['followers']:,}")
print(f"Posts fetched: {len(data['posts'])}")

if data['posts']:
    print(f"\nSample post:")
    p = data['posts'][0]
    print(f"  Text: {p['text'][:100]}...")
    print(f"  Likes: {p['likes']}, Retweets: {p['retweets']}, Replies: {p['replies']}, Views: {p['views']}")

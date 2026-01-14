from data_adapter import get_dashboard_data

data = get_dashboard_data('vedantbuilds', 'vedantswami')
posts = data['recent_feed'][:5]

print('=== TOP 5 POSTS ===\n')
for i, p in enumerate(posts):
    print(f"{i+1}. {p['platform'].upper()}")
    print(f"   Likes: {p['likes']}, Comments: {p['comments']}, Shares: {p['shares']}")
    print(f"   Virality Score: {p['virality_score']}, Grade: {p['grade']}")
    print()

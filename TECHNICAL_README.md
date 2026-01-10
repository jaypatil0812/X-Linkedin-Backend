# GrowthOS Data Engine - Technical Documentation

**For**: Anish (Tech Cofounder)  
**Date**: January 10, 2026  
**Status**: Production Ready

---

## 🏗️ System Architecture

### Two Independent Engines

```
┌─────────────────────────────────────────────────────────────┐
│                    GrowthOS Data Engine                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────────────┐      ┌──────────────────────┐   │
│  │   Twitter Engine     │      │   LinkedIn Engine    │   │
│  ├──────────────────────┤      ├──────────────────────┤   │
│  │ • main.py            │      │ • linkedin_engine.py │   │
│  │ • twitter_config.py  │      │ • linkedin_config.py │   │
│  │ • view_insights.py   │      │                      │   │
│  └──────────────────────┘      └──────────────────────┘   │
│           │                              │                 │
│           ▼                              ▼                 │
│  ┌──────────────────────┐      ┌──────────────────────┐   │
│  │ Twitter API          │      │ LinkedIn API         │   │
│  │ (twitter241)         │      │ (fresh-linkedin)     │   │
│  └──────────────────────┘      └──────────────────────┘   │
│           │                              │                 │
│           ▼                              ▼                 │
│  ┌─────────────────────────────────────────────────────┐  │
│  │              data/ directory                        │  │
│  │  • twitter_viral_YYYY-MM-DD.json                    │  │
│  │  • linkedin_viral_YYYY-MM-DD.json                   │  │
│  └─────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## 📊 API Usage & Call Limits

### Twitter Engine (`main.py`)

**API**: Twitter241 (RapidAPI)  
**Endpoint**: `/search-v3`

**API Calls Per Run**:
- **Per Keyword**: 1 call
- **Total**: 3 calls (SaaS, MRR, VC Investment)

**Monthly Usage**:
- Daily runs: 3 × 30 = **90 calls/month**
- With free tier (usually 500 calls/month): ✅ Safe

**Rate Limiting**:
- Built into RapidAPI
- Current config: No retry logic
- Recommendation: Add exponential backoff if hitting limits

### LinkedIn Engine (`linkedin_engine.py`)

**API**: Fresh LinkedIn Scraper API (RapidAPI)  
**Multiple Endpoints Used**

**API Calls Per Run**:

| Step | Endpoint | Calls | Description |
|------|----------|-------|-------------|
| 1. Profile Resolution | `/user/profile` | **5** | Get URN from username (1 per influencer) |
| 2. Follower Count | `/user/profile` | **5** | Get follower count (reuses same call) |
| 3. Fetch Posts | `/user/posts` | **5** | Get 10 posts per influencer |
| 4. Engagement (Optional) | `/post/reactions` + `/post/comments` | **0-100** | 2 calls per post if engagement missing |

**Total Per Run**:
- **Minimum**: 10 calls (if posts have engagement)
- **Maximum**: 110 calls (if fetching engagement separately)
- **Current Default**: ~10-15 calls

**Monthly Usage**:
- Weekly runs: 15 × 4 = **60 calls/month**
- With free tier (50 calls/month): ⚠️ **Tight fit**
- Recommendation: Use paid tier or reduce to 3 influencers

**Critical**: LinkedIn engagement endpoints (`/post/reactions`, `/post/comments`) can quickly exhaust quota. Current implementation only calls them if post object lacks engagement data.

---

## 🔧 Technical Implementation

### Twitter Engine Flow

```python
# 1. Build Search Query
query = build_search_query("SaaS", SEARCH_PARAMS)
# Result: "SaaS min_faves:200 -filter:replies -filter:links filter:safe lang:en"

# 2. API Call
response = requests.get(API_URL, params={"query": query})

# 3. Parse Response
tweets = parse_and_filter_tweets(response.json(), min_likes=200)
# Extracts: text, likes, author, followers, viral_score

# 4. Filter by Follower Range
if 10000 <= author_followers <= 20000:
    # Calculate viral score
    viral_score = (likes / followers) * 100
    
    if viral_score >= 5.0:
        save_tweet()

# 5. Save to JSON
save_to_local_storage(tweets, keyword)
# Output: data/twitter_viral_2026-01-10.json
```

### LinkedIn Engine Flow

```python
# 1. Extract Username from URL
username = extract_username('https://linkedin.com/in/justinwelsh')
# Result: 'justinwelsh'

# 2. Resolve URN (API Call #1)
urn = get_linkedin_urn(username)
# API: /user/profile?username=justinwelsh
# Result: 'ACoAABCtiL8B26nfi3Nbpo_AM8ngg4LeClT1Wh8'

# 3. Get Follower Count (Reuses profile data)
follower_count = get_follower_count(username)
# Result: 450000

# 4. Fetch Posts (API Call #2)
posts = fetch_posts(urn, posts_per_user=10)
# API: /user/posts?urn=ACoAAB...&page=1
# Returns: 10 posts

# 5. Parse & Calculate Viral Score
for post in posts:
    viral_score = (likes / follower_count) * 100
    
    if viral_score >= 2.0:
        save_post()

# 6. Save to JSON
save_to_json(viral_posts, profiles_processed)
# Output: data/linkedin_viral_2026-01-10.json
```

---

## 📁 Data Structure

### Output Format (Both Systems)

```json
{
  "metadata": {
    "date_fetched": "2026-01-10T23:55:00.000Z",
    "profiles_fetched": ["https://linkedin.com/in/justinwelsh"],
    "total_posts": 15,
    "min_viral_score": 2.0
  },
  "posts": [
    {
      "text": "Full post content here...",
      "likes": 1200,
      "replies": 45,
      "retweets": 30,
      "author": "justinwelsh",
      "author_name": "Justin Welsh",
      "author_followers": 450000,
      "viral_score": 0.27,
      "url": "https://linkedin.com/feed/update/...",
      "posted_date": "2026-01-08T..."
    }
  ]
}
```

### File Naming Convention

- **Twitter**: `data/twitter_viral_YYYY-MM-DD.json`
- **LinkedIn**: `data/linkedin_viral_YYYY-MM-DD.json`
- **Auto-appending**: Multiple runs on same day append to same file

---

## ⚙️ Configuration

### Twitter (`twitter_config.py`)

```python
# API Credentials
RAPIDAPI_KEY = "your_key_here"

# Search Parameters
TWITTER_KEYWORDS = ['SaaS', 'MRR', 'VC Investment']

SEARCH_PARAMS = {
    'min_likes': 200,          # Twitter API filter
    'filter_replies': True,    # Exclude reply tweets
    'filter_links': True,      # Exclude tweets with links
    'only_text': True,         # Text-only (no media)
    'lang': 'en'               # English only
}

# Virality Filtering (Post-API)
VIRALITY_SETTINGS = {
    'min_followers': 10000,    # Aspiring creators
    'max_followers': 20000,    # Not mega-influencers
    'min_viral_score': 5.0     # 5% engagement rate
}
```

**Why These Numbers?**
- **10k-20k followers**: "Aspiring creator gems" - high engagement, relatable content
- **5% viral score**: Tweet with 1k likes from 20k follower account
- **200 min_likes**: Filters noise, keeps quality

### LinkedIn (`linkedin_config.py`)

```python
# API Credentials
RAPIDAPI_KEY = "a53122f278msh2970da9ccddfb5fp134cc4jsn51501c017cba"

# Target Influencers
LINKEDIN_TARGETS = [
    'https://www.linkedin.com/in/justinwelsh',
    'https://www.linkedin.com/in/sahilbloom',
    'https://www.linkedin.com/in/houck',
    'https://www.linkedin.com/in/gregisenberg',
    'https://www.linkedin.com/in/danmartell'
]

# Parameters
LINKEDIN_PARAMS = {
    'min_viral_score': 2.0,    # 2% engagement
    'posts_per_user': 10       # Last 10 posts
}
```

**Why These Settings?**
- **5 influencers**: Curated list of top SaaS/creator economy thought leaders
- **10 posts**: Captures ~1-2 weeks of content
- **2% threshold**: LinkedIn engagement is lower than Twitter (different algorithm)

---

## 🚨 Error Handling & Edge Cases

### Twitter Engine

**Handled**:
- ✅ Empty API response (no tweets found)
- ✅ Missing fields in tweet object
- ✅ Tweets without author data
- ✅ Invalid follower counts (defaults to 0)

**Not Handled**:
- ⚠️ Rate limiting (no retry logic)
- ⚠️ Network timeouts (relies on requests default)

### LinkedIn Engine

**Handled**:
- ✅ Profile URL parsing failures
- ✅ URN resolution failures (skips profile)
- ✅ Empty posts response
- ✅ Missing engagement data (defaults to 0)

**Not Handled**:
- ⚠️ Rate limiting (silent failures)
- ⚠️ Invalid URN formats

**Recommendation**: Add try/except with exponential backoff for production

---

## 🔒 Security Considerations

### API Keys
- **Storage**: Hardcoded in config files (NOT ideal)
- **Recommendation**: Move to environment variables
  ```python
  import os
  RAPIDAPI_KEY = os.getenv('RAPIDAPI_KEY', 'fallback_key')
  ```

### Data Privacy
- **No PII stored**: Only public post content
- **User handles**: Publicly available information
- **Compliance**: GDPR-friendly (public data only)

---

## 📈 Scalability

### Current Limitations

| Aspect | Current | Bottleneck |
|--------|---------|------------|
| Twitter Keywords | 3 | API calls (linear growth) |
| LinkedIn Influencers | 5 | API quota (50/month free) |
| Posts per run | ~15-50 | Storage (negligible) |
| Concurrent requests | 1 | Network I/O |

### Scaling Options

1. **Horizontal Scaling**:
   - Run multiple API keys in rotation
   - Distribute keywords across keys

2. **Caching**:
   - Store API responses for 24h
   - Reduce redundant calls

3. **Async Requests**:
   ```python
   import asyncio
   import aiohttp
   
   # Fetch all keywords concurrently
   results = await asyncio.gather(*[
       fetch_keyword(kw) for kw in KEYWORDS
   ])
   ```

4. **Database Storage**:
   - Current: JSON files
   - Scale to: PostgreSQL/MongoDB
   - Enables querying, deduplication

---

## 🧪 Testing

### Manual Testing

```bash
# Twitter (3 API calls)
python main.py
# Check: data/twitter_viral_2026-01-10.json

# LinkedIn (10-15 API calls)
python linkedin_engine.py
# Check: data/linkedin_viral_2026-01-10.json

# Generate Twitter report
python view_insights.py
# Check: data/report.md
```

### Verification Checklist

- [ ] API keys valid
- [ ] Output files created
- [ ] JSON structure correct
- [ ] Viral scores calculated
- [ ] No duplicate posts
- [ ] Console output shows progress
- [ ] Error messages clear

---

## 📦 Dependencies

```bash
pip install requests
```

**That's it!** No heavy frameworks. Minimal dependencies.

**Python Version**: 3.7+ (tested on 3.13)

---

## 🔧 Maintenance

### Monthly Tasks
- [ ] Check API call usage (RapidAPI dashboard)
- [ ] Verify both engines still work
- [ ] Clean up old JSON files (>30 days)

### As Needed
- [ ] Add new keywords (Twitter)
- [ ] Update influencer list (LinkedIn)
- [ ] Adjust viral score thresholds
- [ ] Archive data to cold storage

---

## 🚀 Deployment Options

### Option 1: Local Cron Job
```bash
# Run daily at 9am
0 9 * * * cd /path/to/Helixar_Engine && python main.py
0 9 * * 0 cd /path/to/Helixar_Engine && python linkedin_engine.py  # Sundays only
```

### Option 2: Cloud Function (AWS Lambda/GCP)
- Package code + dependencies
- Set CloudWatch schedule
- Store output in S3/Cloud Storage

### Option 3: GitHub Actions
```yaml
name: Run Data Engine
on:
  schedule:
    - cron: '0 9 * * *'  # Daily 9am UTC
jobs:
  twitter:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - run: python main.py
      - uses: actions/upload-artifact@v2
        with:
          path: data/
```

---

## 📞 Support

**Technical Questions**: Check inline comments in code  
**API Issues**: RapidAPI support  
**Bugs**: Review error logs in console output

---

**Built by**: Jay & Antigravity  
**Last Updated**: January 10, 2026  
**Version**: 1.0 (Production)

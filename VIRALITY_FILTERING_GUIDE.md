# Virality Score & Follower Filtering - Feature Guide

## 🎯 What This Does

Filters tweets to find **"Aspiring Creator Gems"** - content from mid-tier creators (1k-50k followers) with exceptional engagement rates.

This helps you avoid:
- ❌ Bots and newbies (<1k followers)
- ❌ Celebrities and mega-influencers (>50k followers)

Instead, you get:
- ✅ Rising stars with authentic engagement
- ✅ Creators in your target demographic
- ✅ Content with high virality potential

## ⚙️ Configuration

In `config.py`:

```python
VIRALITY_SETTINGS = {
    'min_followers': 1000,      # (> 1k) Avoids bots/newbies
    'max_followers': 50000,     # (< 50k) Avoids celebs/huge influencers
    'min_viral_score': 1.0      # (> 1.0%) The Virality Score threshold
}
```

## 📊 Virality Score Formula

```
Virality Score = (Likes / Followers) × 100
```

**Examples**:
- 500 likes from 10k followers = **5% virality** ✅ EXCELLENT
- 1000 likes from 100k followers = **1% virality** ✅ GOOD
- 100 likes from 50k followers = **0.2% virality** ❌ BELOW THRESHOLD

## 🎮 How It Works

### 1. Follower Range Filter
```
IF followers < 1,000:
    SKIP (too few followers - likely bot/newbie)

IF followers > 50,000:
    SKIP (too many followers - celebrity/influencer)
```

### 2. Virality Score Filter
```
Calculate: viral_score = (likes / followers) × 100

IF viral_score < 1.0%:
    SKIP (low engagement rate)
```

### 3. Console Output

**Skipped tweets**:
```
[SKIP] @elonmusk (Too many followers: 150,000,000)
[SKIP] @random_bot (Too few followers: 234)
[SKIP] @low_engagement (Low virality: 0.3% < 1.0%)
```

**Found gems**:
```
[+] FOUND GEM: @juliarturc (13,317 followers, 10,620 likes) -> Score: 79.7%
[+] FOUND GEM: @DanKulkov (42,500 followers, 693 likes) -> Score: 1.63%
```

## 📄 Saved Data Format

Each tweet now includes:

```json
{
  "text": "Tweet content here...",
  "likes": 10620,
  "replies": 234,
  "retweets": 456,
  "author": "juliarturc",
  "author_name": "Julia R",
  "author_followers": 13317,
  "viral_score": 79.7,
  "url": "https://twitter.com/..."
}
```

## 🎨 Report Format

The generated `report.md` now shows:

```markdown
## 1. @juliarturc

**Julia R** (13,317 followers)

**Engagement**: Likes: 10,620 | Retweets: 456 | Replies: 234

**Virality Score**: 79.7% (likes/followers ratio)

"Tweet content goes here..."

[View original tweet](...)
```

## 🔧 Customization Examples

### More Restrictive (Micro-Influencers Only)
```python
VIRALITY_SETTINGS = {
    'min_followers': 1000,
    'max_followers': 10000,     # Only 1k-10k range
    'min_viral_score': 2.0      # Higher bar (2%)
}
```

### Broader Range (Include Larger Creators)
```python
VIRALITY_SETTINGS = {
    'min_followers': 500,
    'max_followers': 100000,    # Up to 100k
    'min_viral_score': 0.5      # Lower bar (0.5%)
}
```

### Performance-Focused (Ultra-High Engagement Only)
```python
VIRALITY_SETTINGS = {
    'min_followers': 5000,
    'max_followers': 30000,
    'min_viral_score': 5.0      # 5%+ only (very rare)
}
```

## ✨ Benefits

1. **Find Hidden Gems**: Discover rising creators before they blow up
2. **Quality Over Quantity**: Focus on genuine engagement, not follower count
3. **Avoid Noise**: Filter out celebrity spam and bot accounts
4. **Actionable Insights**: See exactly why each tweet was included
5. **Data-Driven**: Track virality scores to understand what works

---

**Pro Tip**: Start with default settings, then adjust based on your findings. Lower `max_followers` to 25k if you want more micro-influencers, or increase `min_viral_score` to 2.0 for only the best-performing content.

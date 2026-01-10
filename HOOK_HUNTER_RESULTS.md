# Hook Hunter Experiment Results

## 🎯 Objective
Find viral **pure text posts** (no images, no links) to analyze opening lines and hooks.

## ⚙️ Configuration Used

```python
TWITTER_KEYWORDS = ['SaaS', 'Writing', 'Growth']

SEARCH_PARAMS = {
    'min_likes': 300,          # High bar for text-only
    'filter_replies': True,    # Only original tweets
    'filter_links': True,      # No link spam - pure thoughts
    'only_text': True,         # NO media - analyze copy only
    'lang': 'en'              # English only
}
```

## 📊 Generated Query

```
SaaS min_faves:300 -filter:replies -filter:links -filter:media lang:en
```

## ✅ Results

- **Total Viral Tweets Found**: 19 text-only posts
- **Combined with previous data**: 68 total tweets in database
- **All meet criteria**: >300 likes, no media, no external links

## 🎣 Sample Viral Hooks Found

### High Engagement Text-Only Posts:
- **@vasuman** (16,646 likes): "Vibe coding is crazy man..."
- **@aakancvedi** (10,989 likes): "Can't wait to open LinkedIn..."
- **@agazdecki** (377 likes): "It takes the average SaaS star..."

## 📄 Output Files

- **Raw Data**: `data/twitter_viral_2026-01-10.json`
- **Formatted Report**: `data/report.md`

## 🔍 Next Steps

You can now:
1. Review `data/report.md` to analyze the opening lines (hooks)
2. Extract patterns from high-performing text-only content
3. Use these as templates for your own content creation
4. Adjust `min_likes` threshold or keywords in `config.py` for more results

## 💡 How to Run Again

```bash
# 1. Edit keywords/parameters in config.py
# 2. Run the data engine
python main.py

# 3. Generate readable report
python view_insights.py
```

---

*The Hook Hunter is designed to find pure storytelling - no visual distractions, just powerful copywriting.*

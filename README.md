# GrowthOS Data Engine - Production Ready

## ✅ What's Shipping

### Twitter Viral Discovery Engine
- **Files**: `main.py` + `twitter_config.py`
- **Output**: `data/twitter_viral_YYYY-MM-DD.json`
- **Features**:
  - Keyword-based search (SaaS, MRR, VC Investment)
  - Follower range filtering (10k-20k)
  - Viral score calculation (likes/followers × 100)
  - 5% virality threshold
  - Text-only mode (Hook Hunter)
  - Report generation (`view_insights.py`)

### LinkedIn Viral Discovery Engine
- **Files**: `linkedin_engine.py` + `linkedin_config.py`
- **Output**: `data/linkedin_viral_YYYY-MM-DD.json`
- **Features**:
  - 5 target influencers
  - 10 posts per influencer
  - Viral score: (Likes / Followers) × 100
  - 2% virality threshold
  - Auto URL → URN resolution
  - Engagement tracking (likes, comments)

## 🚀 Quick Start

### Twitter
```bash
python main.py                 # Fetch viral tweets
python view_insights.py        # Generate report
```

### LinkedIn
```bash
python linkedin_engine.py      # Fetch viral LinkedIn posts
```

## 📁 Clean Project Structure

```
Helixar_Engine/
├── Core Engines/
│   ├── main.py              # Twitter scraper
│   ├── linkedin_engine.py   # LinkedIn scraper
│   └── view_insights.py     # Twitter report generator
│
├── Configuration/
│   ├── twitter_config.py    # Twitter settings
│   └── linkedin_config.py   # LinkedIn settings
│
├── Data/
│   └── data/
│       ├── twitter_viral_*.json
│       └── linkedin_viral_*.json
│
└── Documentation/
    ├── README.md
    ├── SEARCH_PARAMS_GUIDE.md
    ├── VIRALITY_FILTERING_GUIDE.md
    └── HOOK_HUNTER_RESULTS.md
```

## ⚙️ Configuration

### Twitter (`twitter_config.py`)
- **API Key**: Twitter/X Search API
- **Keywords**: SaaS, MRR, VC Investment
- **Follower Range**: 10k-20k
- **Viral Threshold**: 5%

### LinkedIn (`linkedin_config.py`)
- **API Key**: Fresh LinkedIn Scraper API
- **Targets**: 5 influencers (justinwelsh, sahilbloom, houck, gregisenberg, danmartell)
- **Posts**: 10 per influencer
- **Viral Threshold**: 2%

## 📊 Product Requirements ✅

### Twitter ✅
- ✅ Keyword search (SaaS, MRR, etc)
- ✅ Min 200 likes filter
- ✅ Follower range (10k-20k)
- ✅ Viral score calculation
- ✅ Text-only mode
- ✅ Report generation

### LinkedIn ✅
- ✅ 5 target influencers
- ✅ Fetch 10 posts per person
- ✅ Viral score: (Likes/Followers) × 100
- ✅ 2% threshold
- ✅ Auto URN resolution
- ✅ JSON storage

## 🎯 Next Steps

1. **Run Twitter**: `python main.py`
2. **Run LinkedIn**: `python linkedin_engine.py`
3. **Review data** in `data/` folder
4. **Adjust configs** as needed
5. **Schedule** for daily/weekly runs

---

**Status**: Production Ready 🚀
**Last Updated**: January 10, 2026

# Configurable Search Parameters - Quick Guide

## 🎛️ Control Knobs in `config.py`

You can now control search behavior by editing the `SEARCH_PARAMS` dictionary in `config.py`:

```python
SEARCH_PARAMS = {
    'min_likes': 200,          # Virality threshold
    'filter_replies': True,    # Exclude reply tweets
    'filter_links': False,     # Exclude tweets with external links
    'require_media': False,    # Only get tweets with images/videos
    'lang': 'en'               # Language filter ('en', 'ja', or None)
}
```

## 📋 How It Works

The `build_search_query()` function in `main.py` dynamically constructs Twitter search queries based on these parameters:

### Example Query Transformations

**Basic keyword**: `SaaS`

**With default params**:
```
SaaS min_faves:200 -filter:replies lang:en
```

**Media-only tweets** (`require_media: True`):
```
SaaS min_faves:200 -filter:replies filter:media lang:en
```

**No external links** (`filter_links: True`):
```
SaaS min_faves:200 -filter:replies -filter:links lang:en
```

**Japanese tweets** (`lang: 'ja'`):
```
SaaS min_faves:200 -filter:replies lang:ja
```

## 🔍 Debug Output

Every time you run `main.py`, you'll see the generated query:

```
[DEBUG] Generated Query String: 'SaaS min_faves:200 -filter:replies lang:en'
[DEBUG] This will be sent to Twitter API
```

## ⚙️ Common Configurations

### High-Quality Content Only
```python
SEARCH_PARAMS = {
    'min_likes': 1000,      # Ultra-viral only
    'filter_replies': True,
    'filter_links': True,   # Original thoughts only
    'require_media': False,
    'lang': 'en'
}
```

### Visual Content Focus
```python
SEARCH_PARAMS = {
    'min_likes': 500,
    'filter_replies': True,
    'filter_links': False,
    'require_media': True,  # Images/videos only
    'lang': None           # Any language
}
```

### Conversation Starters
```python
SEARCH_PARAMS = {
    'min_likes': 200,
    'filter_replies': False,  # Include replies
    'filter_links': False,
    'require_media': False,
    'lang': 'en'
}
```

## 🚀 Usage

1. Edit `SEARCH_PARAMS` in `config.py`
2. Run `python main.py`
3. Check the debug output to verify your query
4. Review results in `data/twitter_viral_YYYY-MM-DD.json`

No code changes needed - just update the config!

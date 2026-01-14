# Phase 3: Production Integration - Setup Instructions

## 🚀 You have NEW production engines!

The system has been upgraded to fetch real user data.

### New Files Created:

1. **`twitter_user_engine.py`** - Fetches Twitter data for @vedantbuilds
2. **`linkedin_user_engine.py`** - Fetches LinkedIn data for vedantswami

### Setup Steps:

#### 1. Copy Example Configs (if not done yet)

```bash
cp twitter_config.example.py twitter_config.py
cp linkedin_config.example.py linkedin_config.py
```

#### 2. Add API Keys

Edit both config files and replace `"YOUR_API_KEY_HERE"` with:
```
a53122f278msh2970da9ccddfb5fp134cc4jsn51501c017cba
```

#### 3. Run the New Engines

```bash
# Fetch Twitter data
python twitter_user_engine.py

# Fetch LinkedIn data  
python linkedin_user_engine.py
```

This will create:
- `data/twitter_user_2026-01-11.json`
- `data/linkedin_user_2026-01-11.json`

#### 4. Refresh Dashboard

In your browser, click the **"🔃 Refresh Data"** button in the sidebar.

You should now see vedantbuilds' real Twitter and LinkedIn metrics!

---

## 📊 What Changed

### Old System (Phase 1-2):
- Searched for viral tweets by keywords
- Generic multi-user approach
- Mock data for dashboard

### New System (Phase 3):
- Fetches specific user's data (vedantbuilds / vedantswami)
- Real follower counts
- Real engagement metrics
- Real post content

### API Endpoints Used:

**Twitter (twitter241)**:
- `/user` - Get user profile
- `/user-tweets` - Get user's recent tweets

**LinkedIn (linkedin-data-api)**:
- `/profile-data-connection-count-posts` - Get everything in one call

---

## 🔧 Troubleshooting

**"No data showing in dashboard"**:
1. Check if API keys are in config files
2. Run the engines to generate JSON files
3. Click "Refresh Data" in dashboard

**"API Error 403"**:
- API key might be invalid
- Check RapidAPI subscription status

**"No posts found"**:
- Check if username is correct in config
- API might be rate-limited

---

## 📁 File Structure

```
Helixar_Engine/
├── Production Engines/
│   ├── twitter_user_engine.py    ← NEW!
│   └── linkedin_user_engine.py   ← NEW!
│
├── Configs/
│   ├── twitter_config.py          (add your API key here)
│   └── linkedin_config.py         (add your API key here)
│
├── Dashboard/
│   ├── dashboard.py               (displays data)
│   └── data_adapter.py            (updated for new file format)
│
└── data/
    ├── twitter_user_*.json        ← NEW format!
    └── linkedin_user_*.json       ← NEW format!
```

---

**Status**: Production integration complete! Ready for real data! 🎉

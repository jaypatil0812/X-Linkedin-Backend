# Helixar Dashboard Installation and Setup

## Prerequisites

- Python 3.8+ (for backend)
- Node.js 18+ (for frontend)

## Backend Setup

### 1. Install Python Dependencies

```bash
cd C:\Users\jaypa\OneDrive\Desktop\Helixar_Engine

# Install required packages
pip install -r requirements.txt
```

This will install:
- Flask (REST API framework)
- Flask-CORS (Cross-origin support)
- pandas (Data processing)
- requests (API calls)

### 2. Verify Data Files

Make sure you have fetched data for your users:

```bash
# Fetch Twitter data
python twitter_user_engine.py

# Fetch LinkedIn data
python linkedin_user_engine.py
```

This creates data files in `data/` directory:
- `data/twitter_user_vedantbuilds.json`
- `data/linkedin_user_vedantswami.json`

### 3. Start Backend Server

```bash
python backend_service.py
```

Backend will start on **http://localhost:5000**

You should see:
```
* Running on http://0.0.0.0:5000
```

## Frontend Setup

### 1. Install Node Dependencies

```bash
cd C:\Users\jaypa\OneDrive\Desktop\Helixar_Engine\dashboard-X-Linkedin

# Install packages
npm install
```

This will install React, TypeScript, Vite, Recharts, and other dependencies.

### 2. Configure Environment

The `.env.local` file is already created with:
```env
VITE_BACKEND_URL=http://localhost:5000
API_KEY=your_gemini_api_key_here
```

Update the `API_KEY` if you want to use Gemini AI insights.

### 3. Start Frontend Dev Server

```bash
npm run dev
```

Frontend will start on **http://localhost:5173** (or another port if 5173 is taken)

## Verification

### 1. Check Backend Health

Open in browser: **http://localhost:5000/api/health**

Should return:
```json
{
  "status": "healthy",
  "service": "Helixar Backend API"
}
```

### 2. Check Dashboard Data

Open in browser: **http://localhost:5000/api/dashboard/vedantbuilds**

Should return JSON with user, pulse_data, recent_feed, and metrics.

### 3 Open Dashboard

Open **http://localhost:5173** in your browser

- Navigate to **Deep Dive** dashboard
- You should see real data from your backend
- Charts, stats, and feed should populate with actual Twitter/LinkedIn data

## Troubleshooting

### Backend Issues

**Error: "Module not found: flask"**
```bash
pip install flask flask-cors
```

**Error: "No such file or directory: data/twitter_user_*.json"**
- Run the data fetching scripts first (see Backend Setup #2)

### Frontend Issues

**Error: "Cannot GET /"**
- Make sure you're in the dashboard-X-Linkedin directory
- Run `npm install` first

**Error: "Failed to load dashboard data"**
- Make sure backend server is running on port 5000
- Check browser console for detailed errors
- Verify CORS is working (Frontend and Backend on different ports is expected)

**Blank page or TypeScript errors**
- Run `npm install` to install dependencies
- Refresh browser with Ctrl+F5

## What's Working

✅ **Deep Dive Dashboard**
- Time-series attention chart with real data
- Stat cards (Impressions, Engagements)
- Recent feed with grades and metrics
- Loading and error states

⚠️ **Command Center Dashboard**
- Still uses mock data (awaiting backend features)
- Topic analysis, competitor gaps, sentiment require future work

## Architecture

```
Backend (Python Flask)
  ├── backend_service.py     - REST API
  ├── data_adapter.py        - Data transformation
  ├── linkedin_user_engine.py - Fetch LinkedIn
  └── twitter_user_engine.py  - Fetch Twitter

Frontend (React/TypeScript)
  ├── services/backendService.ts    - API client
  ├── components/DeepDiveDashboard.tsx  - Main dashboard
  ├── components/AttentionChart.tsx     - Charts
  └── components/RecentFeed.tsx         - Post list
```

## Next Steps

To enable Command Center features:
1. Add competitor tracking to backend
2. Implement topic extraction (NLP)
3. Add sentiment analysis
4. Fetch and analyze comments
5. Build trend detection system

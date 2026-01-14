"""
Helixar Backend - FastAPI Server
=================================
Bridge layer between data_adapter.py and React frontend.
Exposes REST API endpoints for dashboard data and viral velocity analytics.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
from typing import Dict, List, Any
import json
import os
import google.generativeai as genai

# Import our existing data adapter
from data_adapter import get_dashboard_data

# Configure Gemini API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)


# Initialize FastAPI app
app = FastAPI(
    title="Helixar API",
    description="Backend API for Helixar Dashboard - Social Media Analytics",
    version="1.0.0"
)


# ==========================================
# CORS Configuration
# ==========================================
# Allow React dev servers (Vite on 5173, Create React App on 3000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite dev server
        "http://localhost:3000",  # Create React App dev server
    ],
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Allow all headers
)


# ==========================================
# Request/Response Models
# ==========================================
class RemixRequest(BaseModel):
    """Request model for /api/remix endpoint"""
    text: str
    style: str = "Negative Curiosity Gap"  # Default framework


class RemixResponse(BaseModel):
    """Response model for /api/remix endpoint"""
    remixed_text: str


class ViralVelocityResponse(BaseModel):
    """Response model for /api/viral-velocity endpoint"""
    velocity: float
    status: str
    top_post: str


# ==========================================
# Helper Functions
# ==========================================
def serialize_dataframe(df):
    """
    Convert pandas DataFrame to JSON-serializable format.
    
    Args:
        df: pandas DataFrame
        
    Returns:
        list: List of dictionaries (records format)
    """
    if df is None or df.empty:
        return []
    
    # Convert DataFrame to records (list of dicts)
    return df.to_dict(orient='records')


def calculate_viral_velocity(feed_items: List[Dict]) -> Dict[str, Any]:
    """
    Calculate views/hour for the top trending post.
    
    Args:
        feed_items: List of recent feed items from data adapter
        
    Returns:
        dict: Velocity metrics with status
    """
    if not feed_items:
        return {
            "velocity": 0.0,
            "status": "no_data",
            "top_post": "No posts available"
        }
    
    # Find top post by impressions
    top_post = max(feed_items, key=lambda x: x.get('impressions', 0))
    
    # Calculate velocity (impressions per hour)
    # Assuming posts are ~24 hours old (adjust based on actual timestamp if available)
    impressions = top_post.get('impressions', 0)
    hours_elapsed = 24  # Default to 24 hours
    velocity = round(impressions / hours_elapsed, 2)
    
    # Determine status based on velocity
    if velocity > 5000:
        status = "viral"
    elif velocity > 1000:
        status = "trending"
    elif velocity > 100:
        status = "growing"
    else:
        status = "stable"
    
    return {
        "velocity": velocity,
        "status": status,
        "top_post": top_post.get('content', 'No content')[:100]
    }


# ==========================================
# API Endpoints
# ==========================================

@app.get("/")
def root():
    """Health check endpoint"""
    return {
        "service": "Helixar API",
        "status": "online",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/api/dashboard")
def get_dashboard():
    """
    Get complete dashboard data from data_adapter.
    
    Returns:
        dict: {
            user: {name, total_audience, profile_pic},
            pulse_data: [...],  # Serialized DataFrame
            recent_feed: [...],
            metrics: {total_impressions, total_engagement, top_platform, post_freq}
        }
    """
    try:
        # Call the existing data adapter function
        data = get_dashboard_data()
        
        # Serialize pandas DataFrame to JSON-compatible format
        data['pulse_data'] = serialize_dataframe(data['pulse_data'])
        
        return data
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error fetching dashboard data: {str(e)}"
        )


@app.get("/api/viral-velocity", response_model=ViralVelocityResponse)
def get_viral_velocity():
    """
    Calculate the viral velocity (views/hour) of the top trending post.
    
    Returns:
        ViralVelocityResponse: {
            velocity: float,  # Views per hour
            status: str,      # "viral" | "trending" | "growing" | "stable"
            top_post: str     # Preview of the top post content
        }
    """
    try:
        # Get dashboard data
        data = get_dashboard_data()
        recent_feed = data.get('recent_feed', [])
        
        # Calculate velocity
        velocity_data = calculate_viral_velocity(recent_feed)
        
        return velocity_data
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error calculating viral velocity: {str(e)}"
        )


@app.post("/api/remix", response_model=RemixResponse)
def remix_hook(request: RemixRequest):
    """
    AI-powered endpoint for remixing social media hooks using Gemini API.
    
    Args:
        request: RemixRequest {text: str, style: str}
        
    Returns:
        RemixResponse: {remixed_text: str}
    """
    try:
        if not GEMINI_API_KEY:
            raise HTTPException(
                status_code=500,
                detail="GEMINI_API_KEY not configured. Please set it in your environment."
            )
        
        # Initialize Gemini model
        model = genai.GenerativeModel('gemini-pro')
        
        # Create prompt for hook remixing
        prompt = f"""Rewrite this social media hook to be more viral using a [{request.style}] framework. 
Keep it under 280 characters.

Original: {request.text}

Remixed:"""
        
        # Generate response
        response = model.generate_content(prompt)
        remixed_text = response.text.strip()
        
        return RemixResponse(remixed_text=remixed_text)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error remixing text: {str(e)}"
        )


# ==========================================
# Additional Utility Endpoints
# ==========================================

@app.get("/api/health")
def health_check():
    """Detailed health check with system status"""
    try:
        # Test if data adapter is working
        data = get_dashboard_data()
        data_available = bool(data.get('recent_feed'))
        
        return {
            "status": "healthy",
            "timestamp": datetime.now().isoformat(),
            "data_adapter": "connected",
            "data_available": data_available,
            "endpoints": {
                "dashboard": "/api/dashboard",
                "viral_velocity": "/api/viral-velocity",
                "remix_hook": "/api/remix-hook"
            }
        }
    except Exception as e:
        return {
            "status": "degraded",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }


# ==========================================
# Development Server Runner
# ==========================================
if __name__ == "__main__":
    import uvicorn
    
    print("🚀 Starting Helixar API Server...")
    print("📍 Server running at: http://localhost:8000")
    print("📚 API Docs: http://localhost:8000/docs")
    print("🔗 CORS enabled for: localhost:5173, localhost:3000")
    print("\n✨ Endpoints:")
    print("  GET  /api/dashboard       - Full dashboard data")
    print("  GET  /api/viral-velocity  - Trending post velocity")
    print("  POST /api/remix-hook      - Text remix (mock)")
    print("  GET  /api/health          - Health check")
    
    uvicorn.run(
        "server:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Auto-reload on code changes
        log_level="info"
    )

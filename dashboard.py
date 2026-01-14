"""
Helixar Dashboard - Interactive User Analytics
==============================================
Pure Streamlit architecture with dynamic user inputs
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from data_adapter import get_dashboard_data
from twitter_user_engine import fetch_twitter_data
from linkedin_user_engine import fetch_linkedin_data, extract_username_from_url


# Page Configuration
st.set_page_config(
    page_title="Helixar Tracking",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Card UI
st.markdown("""
<style>
    /* Force light background */
    .main {
        background-color: #F0F2F6;
    }
    
    .stApp {
        background-color: #F0F2F6;
    }
    
    /* Metric Card Styling */
    .metric-card {
        background: white;
        padding: 25px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        margin-bottom: 20px;
        border: 1px solid rgba(0,0,0,0.05);
    }
    
    .metric-title {
        font-size: 14px;
        color: #666;
        font-weight: 500;
        margin-bottom: 8px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .metric-value {
        font-size: 32px;
        font-weight: 700;
        color: #000;
        margin-bottom: 5px;
    }
    
    /* Grade Badge Styling */
    .grade-S {
        background: linear-gradient(135deg, #FCD34D, #F59E0B);
        color: #000;
        padding: 4px 10px;
        border-radius: 6px;
        font-weight: 700;
        font-size: 14px;
    }
    
    .grade-A {
        background: linear-gradient(135deg, #93C5FD, #3B82F6);
        color: white;
        padding: 4px 10px;
        border-radius: 6px;
        font-weight: 700;
        font-size: 14px;
    }
    
    .grade-B {
        background: linear-gradient(135deg, #C4B5FD, #8B5CF6);
        color: white;
        padding: 4px 10px;
        border-radius: 6px;
        font-weight: 700;
        font-size: 14px;
    }
    
    .grade-C {
        background: #D1D5DB;
        color: #4B5563;
        padding: 4px 10px;
        border-radius: 6px;
        font-weight: 700;
        font-size: 14px;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'data_loaded' not in st.session_state:
    st.session_state.data_loaded = False
    st.session_state.twitter_user = None
    st.session_state.linkedin_user = None

# ==========================================
# SIDEBAR: Control Center
# ==========================================
with st.sidebar:
    st.title("⚡ Helixar Tracking")
    st.markdown("---")
    
    st.subheader("🎯 User Analysis")
    
    # Input fields
    twitter_handle = st.text_input(
        "Twitter Handle", 
        placeholder="vedantbuilds",
        help="Enter username without @ symbol"
    )
    
    linkedin_url = st.text_input(
        "LinkedIn URL", 
        placeholder="https://www.linkedin.com/in/vedantswami/",
        help="Enter full LinkedIn profile URL"
    )
    
    # Analyze User button
    analyze_button = st.button("🔍 Analyze User", type="primary", use_container_width=True)
    
    if analyze_button:
        if twitter_handle or linkedin_url:
            with st.spinner('Running Data Engines...'):
                success = True
                
                # Fetch Twitter data
                if twitter_handle:
                    st.info(f"Fetching Twitter data for @{twitter_handle}...")
                    twitter_result = fetch_twitter_data(twitter_handle)
                    if twitter_result:
                        st.session_state.twitter_user = twitter_handle
                    else:
                        st.error(f"Failed to fetch Twitter data for @{twitter_handle}")
                        success = False
                
                # Fetch LinkedIn data
                if linkedin_url:
                    linkedin_username = extract_username_from_url(linkedin_url)
                    st.info(f"Fetching LinkedIn data for {linkedin_username}...")
                    linkedin_result = fetch_linkedin_data(linkedin_url)
                    if linkedin_result:
                        st.session_state.linkedin_user = linkedin_username
                    else:
                        st.error(f"Failed to fetch LinkedIn data")
                        success = False
                
                if success:
                    st.session_state.data_loaded = True
                    st.success("✅ Data fetched successfully!")
                    st.rerun()
        else:
            st.warning("⚠️ Please enter at least one username or URL")
    
    st.markdown("---")
    
    # Show current loaded user
    if st.session_state.data_loaded:
        st.caption("**Currently Loaded:**")
        if st.session_state.twitter_user:
            st.caption(f"🐦 Twitter: @{st.session_state.twitter_user}")
        if st.session_state.linkedin_user:
            st.caption(f"💼 LinkedIn: {st.session_state.linkedin_user}")
    
    st.markdown("---")
    st.caption("🔮 Powered by Helixar AI")
    st.caption("Version: v2.0")

# ==========================================
# MAIN DASHBOARD
# ==========================================

# Load data
if st.session_state.data_loaded:
    data = get_dashboard_data(
        twitter_user=st.session_state.twitter_user,
        linkedin_user=st.session_state.linkedin_user
    )
else:
    # Try to load default data if available
    try:
        data = get_dashboard_data()
    except:
        data = None

if data and data['recent_feed']:
    # ==========================================
    # HEADER
    # ==========================================
    st.title(f"Welcome back, {data['user']['name']} 👋")
    st.caption(f"Total Audience: **{data['user']['total_audience']:,}** followers")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # ==========================================
    # ZONE 1: HUD (Metric Cards)
    # ==========================================
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">📊 Total Impressions</div>
            <div class="metric-value">{data['metrics']['total_impressions']:,}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">💬 Total Engagement</div>
            <div class="metric-value">{data['metrics']['total_engagement']:,}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">🏆 Top Platform</div>
            <div class="metric-value">{data['metrics']['top_platform']}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">📝 Total Posts</div>
            <div class="metric-value">{data['metrics']['post_freq']}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # ==========================================
    # ZONE 2: THE PULSE (Engagement Chart)
    # ==========================================
    st.markdown("### 📈 The Pulse - 28 Day Performance")
    
    if not data['pulse_data'].empty:
        # Metric toggle
        metric_toggle = st.radio(
            "Select Metric:",
            options=["Impressions", "Engagement"],
            horizontal=True
        )
        
        # Create chart
        fig = px.line(
            data['pulse_data'],
            x='Date',
            y=metric_toggle,
            color='Platform',
            markers=True,
            color_discrete_map={'Twitter': '#1DA1F2', 'LinkedIn': '#0A66C2'}
        )
        
        fig.update_layout(
            plot_bgcolor='white',
            paper_bgcolor='white',
            font=dict(color='#000', size=12),
            xaxis=dict(
                showgrid=True,
                gridcolor='#F3F4F6',
                linecolor='#E5E7EB'
            ),
            yaxis=dict(
                showgrid=True,
                gridcolor='#F3F4F6',
                linecolor='#E5E7EB'
            ),
            hovermode='x unified',
            height=400,
            margin=dict(l=0, r=0, t=30, b=0)
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # ==========================================
    # ZONE 3: THE FEED (Top 20 Posts with Virality Scores)
    # ==========================================
    st.markdown("### 🎯 Strategy Feed - Top 20 Posts by Virality")
    
    # Convert feed to DataFrame for table display
    feed_df = pd.DataFrame(data['recent_feed'])
    
    # Create display dataframe with selected columns
    display_df = pd.DataFrame({
        '🌐': feed_df['platform'].apply(lambda x: '🐦 Twitter' if x == 'twitter' else '💼 LinkedIn'),
        'Content': feed_df['content'].apply(lambda x: x[:100] + '...' if len(x) > 100 else x),
        '❤️ Likes': feed_df['likes'],
        '💬 Comments': feed_df['comments'],
        '🔄 Shares': feed_df['shares'],
        '🔥 Virality': feed_df['virality_score'],
        'Grade': feed_df['grade']
    })
    
    # Style the dataframe
    def style_grade(val):
        if val == 'S':
            return 'background-color: #FCD34D; color: #000; font-weight: bold;'
        elif val == 'A':
            return 'background-color: #93C5FD; color: white; font-weight: bold;'
        elif val == 'B':
            return 'background-color: #C4B5FD; color: white; font-weight: bold;'
        else:
            return 'background-color: #D1D5DB; color: #4B5563; font-weight: bold;'
    
    def style_virality(val):
        if val > 80:
            return 'color: #F59E0B; font-weight: bold;'
        elif val > 50:
            return 'color: #3B82F6; font-weight: bold;'
        elif val > 20:
            return 'color: #8B5CF6; font-weight: bold;'
        else:
            return 'color: #6B7280;'
    
    # Apply styling
    styled_df = display_df.style.applymap(
        style_grade, subset=['Grade']
    ).applymap(
        style_virality, subset=['🔥 Virality']
    ).format({
        '❤️ Likes': '{:,}',
        '💬 Comments': '{:,}',
        '🔄 Shares': '{:,}'
    })
    
    # Display the table
    st.dataframe(
        styled_df,
        use_container_width=True,
        height=600,
        hide_index=True
    )
    
    # Quick Stats
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        s_count = len([x for x in data['recent_feed'] if x['grade'] == 'S'])
        st.metric("🌟 S-Grade Posts", s_count)
    
    with col2:
        avg_virality = sum([x['virality_score'] for x in data['recent_feed']]) / len(data['recent_feed'])
        st.metric("📊 Avg Virality Score", f"{avg_virality:.1f}")
    
    with col3:
        total_engagement = sum([x['engagement'] for x in data['recent_feed']])
        st.metric("💥 Total Engagement", f"{total_engagement:,}")

else:
    # ==========================================
    # EMPTY STATE
    # ==========================================
    st.title("⚡ Helixar Tracking Dashboard")
    
    st.markdown("""
    ## Welcome to Helixar! 👋
    
    ### Get Started:
    1. Enter a **Twitter handle** (e.g., `vedantbuilds`) in the sidebar
    2. Enter a **LinkedIn URL** (e.g., `https://www.linkedin.com/in/vedantswami/`)
    3. Click **"Analyze User"** to fetch data and generate analytics
    
    ### What You'll See:
    - 📊 **User Stats**: Total audience, impressions, engagement
    - 📈 **The Pulse**: 28-day performance trends
    - 🎯 **Strategy Feed**: Top 20 posts ranked by **Virality Score**
    - 🔥 **Virality Grades**: S, A, B, C ratings for each post
    
    ---
    
    *No data loaded yet. Use the sidebar to analyze a user.*
    """)

# ==========================================
# FOOTER
# ==========================================
st.markdown("<br><br>", unsafe_allow_html=True)
st.caption("🔮 Powered by Helixar AI • Data Engine v2.0")

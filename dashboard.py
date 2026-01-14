"""
Helixar Dashboard - Premium Card UI
===================================
Phase 2: Polished SaaS dashboard with white card design
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from data_adapter import get_dashboard_data


# Page Configuration
st.set_page_config(
    page_title="Helixar Dashboard",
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
    
    .metric-delta {
        font-size: 14px;
        color: #10B981;
        font-weight: 600;
    }
    
    .metric-delta.negative {
        color: #EF4444;
    }
    
    /* Chart Card */
    .chart-card {
        background: white;
        padding: 25px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        margin-bottom: 20px;
        border: 1px solid rgba(0,0,0,0.05);
    }
    
    .chart-title {
        font-size: 18px;
        font-weight: 700;
        color: #000;
        margin-bottom: 15px;
    }
    
    /* Feed Card */
    .feed-card {
        background: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        margin-bottom: 15px;
        border: 1px solid rgba(0,0,0,0.05);
        transition: all 0.2s;
    }
    
    .feed-card:hover {
        box-shadow: 0 4px 12px rgba(0,0,0,0.12);
        transform: translateY(-2px);
    }
    
    .platform-icon {
        display: inline-block;
        width: 40px;
        height: 40px;
        border-radius: 50%;
        text-align: center;
        line-height: 40px;
        font-size: 20px;
        margin-right: 15px;
        vertical-align: middle;
    }
    
    .twitter-icon {
        background: #E8F5FE;
    }
    
    .linkedin-icon {
        background: #E7F3FF;
    }
    
    .grade-badge {
        display: inline-block;
        padding: 6px 14px;
        border-radius: 8px;
        font-weight: 700;
        font-size: 14px;
        letter-spacing: 0.5px;
    }
    
    .grade-S {
        background: linear-gradient(135deg, #FCD34D, #F59E0B);
        color: #000;
    }
    
    .grade-A {
        background: linear-gradient(135deg, #93C5FD, #3B82F6);
        color: white;
    }
    
    .grade-B {
        background: linear-gradient(135deg, #C4B5FD, #8B5CF6);
        color: white;
    }
    
    .grade-C {
        background: #D1D5DB;
        color: #4B5563;
    }
    
    .feed-content {
        font-size: 15px;
        color: #1F2937;
        font-weight: 500;
        margin-bottom: 8px;
    }
    
    .feed-meta {
        font-size: 13px;
        color: #6B7280;
    }
    
    .impressions-count {
        font-size: 18px;
        font-weight: 700;
        color: #000;
    }
    
    /* Winner's Circle Card */
    .winner-card {
        background: linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%);
        padding: 25px;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(245, 158, 11, 0.2);
        border: 2px solid #F59E0B;
    }
    
    .winner-title {
        font-size: 16px;
        font-weight: 700;
        color: #92400E;
        margin-bottom: 15px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .winner-content {
        background: white;
        padding: 15px;
        border-radius: 8px;
        font-size: 14px;
        color: #1F2937;
        font-weight: 500;
    }
    
    /* Section Headers */
    .section-header {
        font-size: 22px;
        font-weight: 700;
        color: #000;
        margin-bottom: 20px;
        margin-top: 30px;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Load Data
data = get_dashboard_data()

# ==========================================
# SIDEBAR: User Controls
# ==========================================
with st.sidebar:
    st.image(data['user']['profile_pic'], width=100)
    st.title("⚡ Helixar")
    st.markdown("---")
    
    st.subheader("🎯 Sync Settings")
    user_handle = st.text_input("User Handle", value="@alexcreator", placeholder="@username")
    
    sync_button = st.button("🔄 Sync Data", type="primary", use_container_width=True)
    
    if sync_button:
        with st.spinner("Syncing..."):
            st.success("✅ Data synced!")
    
    # Refresh button to reload real data
    if st.button("🔃 Refresh Data", use_container_width=True):
        st.rerun()
    
    st.markdown("---")
    st.caption("Last sync: 2 hours ago")
    st.caption("Version: v1.0")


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
        <div class="metric-delta">↑ 12.5% vs last month</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">💬 Total Engagement</div>
        <div class="metric-value">{data['metrics']['total_engagement']:,}</div>
        <div class="metric-delta">↑ 8.3% vs last month</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">🏆 Top Platform</div>
        <div class="metric-value">{data['metrics']['top_platform']}</div>
        <div class="metric-delta">Leading by 15%</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">📝 Post Frequency</div>
        <div class="metric-value">{data['metrics']['post_freq']}</div>
        <div class="metric-delta">↑ 2 vs last month</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)


# ==========================================
# ZONE 2: THE PULSE (Chart Card)
# ==========================================
st.markdown('<div class="section-header">📈 The Pulse - 28 Day Performance</div>', unsafe_allow_html=True)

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

# Wrap chart in card
st.markdown('<div class="chart-card">', unsafe_allow_html=True)
st.plotly_chart(fig, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)


# ==========================================
# ZONE 3: STRATEGY FEED + WINNER'S CIRCLE
# ==========================================
st.markdown('<div class="section-header">🎯 Strategy Feed & Champions</div>', unsafe_allow_html=True)

# Create two columns: Feed (70%) and Winner's Circle (30%)
feed_col, winner_col = st.columns([7, 3])

# LEFT: Strategy Feed
with feed_col:
    for post in data['recent_feed'][:8]:  # Show 8 posts
        platform_icon = "🐦" if post['platform'] == 'twitter' else "💼"
        platform_class = "twitter-icon" if post['platform'] == 'twitter' else "linkedin-icon"
        
        st.markdown(f"""
        <div class="feed-card">
            <div style="display: flex; align-items: center; justify-content: space-between;">
                <div style="flex: 1; display: flex; align-items: center;">
                    <span class="platform-icon {platform_class}">{platform_icon}</span>
                    <div>
                        <div class="feed-content">{post['content'][:100]}...</div>
                        <div class="feed-meta">{post['date']}</div>
                    </div>
                </div>
                <div style="text-align: right; margin-left: 20px;">
                    <div class="impressions-count">{post['impressions']:,}</div>
                    <div style="margin-top: 8px;">
                        <span class="grade-badge grade-{post['grade']}">{post['grade']}</span>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# RIGHT: Winner's Circle
with winner_col:
    # Find top post
    top_post = max(data['recent_feed'], key=lambda x: x['impressions'])
    
    st.markdown(f"""
    <div class="winner-card">
        <div class="winner-title">🏆 Top Post of the Month</div>
        <div class="winner-content">
            <div style="margin-bottom: 10px;">
                <strong>{top_post['content'][:80]}...</strong>
            </div>
            <div style="font-size: 24px; font-weight: 700; color: #92400E; margin-top: 15px;">
                {top_post['impressions']:,}
            </div>
            <div style="font-size: 12px; color: #78350F; margin-top: 5px;">
                impressions
            </div>
            <div style="margin-top: 15px;">
                <span class="grade-badge grade-{top_post['grade']}">{top_post['grade']} Grade</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Platform breakdown
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">Platform Split</div>
        <div style="margin-top: 15px;">
            <div style="margin-bottom: 10px;">
                <span style="color: #1DA1F2; font-weight: 700;">🐦 Twitter</span>
                <div style="background: #E8F5FE; height: 8px; border-radius: 4px; margin-top: 5px;">
                    <div style="background: #1DA1F2; width: 55%; height: 100%; border-radius: 4px;"></div>
                </div>
            </div>
            <div>
                <span style="color: #0A66C2; font-weight: 700;">💼 LinkedIn</span>
                <div style="background: #E7F3FF; height: 8px; border-radius: 4px; margin-top: 5px;">
                    <div style="background: #0A66C2; width: 45%; height: 100%; border-radius: 4px;"></div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# FOOTER
# ==========================================
st.markdown("<br><br>", unsafe_allow_html=True)
st.caption("🔮 Powered by Helixar AI • Data Engine v1.0")

"""
app.py
Sales Productivity Decline — Post-Restructuring Analytics Dashboard
Run: streamlit run app.py
"""

import streamlit as st
import pandas as pd

# ── Page config (MUST be first Streamlit call) ──────────────────────
st.set_page_config(
    page_title="Sales Productivity Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ───────────────────────────────────────────────────────
st.markdown("""
<style>
    /* Import font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* Global */
    html, body, [class*="css"] { font-family: 'Inter', sans-serif !important; }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1F3864 0%, #2E5FA3 100%);
        min-width: 260px !important;
    }
    section[data-testid="stSidebar"] * { color: white !important; }
    section[data-testid="stSidebar"] .stRadio label {
        background: rgba(255,255,255,0.08);
        border-radius: 8px;
        padding: 8px 14px;
        margin-bottom: 4px;
        display: block;
        cursor: pointer;
        transition: background 0.2s;
        font-size: 14px;
    }
    section[data-testid="stSidebar"] .stRadio label:hover {
        background: rgba(255,255,255,0.18) !important;
    }

    /* Main content */
    .main .block-container {
        padding: 1.5rem 2rem 2rem 2rem !important;
        max-width: 1400px;
    }

    /* Metrics */
    [data-testid="metric-container"] {
        background: #F4F7FB;
        border: 1px solid #E0E8F4;
        border-radius: 10px;
        padding: 14px !important;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
        background: #F4F7FB;
        border-radius: 8px;
        padding: 4px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 6px;
        padding: 8px 16px;
        font-size: 13px;
        font-weight: 500;
    }
    .stTabs [aria-selected="true"] {
        background: #1F3864 !important;
        color: white !important;
    }

    /* Expander */
    .streamlit-expanderHeader {
        font-weight: 600;
        font-size: 14px;
        background: #F4F7FB;
        border-radius: 8px;
    }

    /* DataFrames */
    .dataframe { font-size: 12px !important; }

    /* Divider */
    hr { border-color: #E0E8F4 !important; margin: 1.5rem 0 !important; }

    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ── Load data ────────────────────────────────────────────────────────
from utils.data_loader import load_data
df = load_data()

# ── Sidebar filters ──────────────────────────────────────────────────
with st.sidebar:
    # Logo / title block
    st.markdown("""
    <div style='text-align:center;padding:20px 0 16px 0;'>
        <div style='font-size:32px;'>📊</div>
        <div style='font-size:16px;font-weight:700;margin-top:4px;'>Sales Analytics</div>
        <div style='font-size:11px;opacity:0.75;margin-top:2px;'>Post-Restructuring Dashboard</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**🔍 Global Filters**")

    # Region filter
    all_regions  = ["All"] + sorted(df["Region"].unique().tolist())
    sel_region   = st.selectbox("Region", all_regions)

    # Role filter
    all_roles    = ["All"] + sorted(df["Sales_Role"].unique().tolist())
    sel_role     = st.selectbox("Sales Role", all_roles)

    # Segment filter
    all_segments = ["All"] + sorted(df["Segment"].unique().tolist())
    sel_segment  = st.selectbox("Segment", all_segments)

    # Recovery filter
    sel_recovery = st.radio("Recovery Status",
                            ["All", "Recovered Only", "Not Recovered Only"])

    st.markdown("---")

    # Navigation
    st.markdown("**📑 Navigation**")
    page = st.radio("", [
        "1 · Executive Summary",
        "2 · Data Understanding",
        "3 · Data Cleaning",
        "4 · EDA — Sales Performance",
        "5 · EDA — People & Engagement",
        "6 · Correlation Analysis",
        "7 · Cross-tabulation",
        "8 · Diagnostic Analytics",
        "9 · Insights & Recommendations",
    ], label_visibility="collapsed")

    st.markdown("---")
    st.markdown(f"""
    <div style='font-size:11px;opacity:0.7;text-align:center;'>
        Dataset: 1,100 employees<br>
        Variables: 145<br>
        Period: 3 years
    </div>
    """, unsafe_allow_html=True)

# ── Apply filters ─────────────────────────────────────────────────────
dff = df.copy()
if sel_region   != "All": dff = dff[dff["Region"]   == sel_region]
if sel_role     != "All": dff = dff[dff["Sales_Role"] == sel_role]
if sel_segment  != "All": dff = dff[dff["Segment"]   == sel_segment]
if sel_recovery == "Recovered Only":     dff = dff[dff["Recovered_Binary"] == 1]
if sel_recovery == "Not Recovered Only": dff = dff[dff["Recovered_Binary"] == 0]

# ── Filter status banner ──────────────────────────────────────────────
if len(dff) < len(df):
    st.info(f"🔍 Filters active — showing **{len(dff):,}** of **{len(df):,}** employees. "
            f"({sel_region} | {sel_role} | {sel_segment} | {sel_recovery})")

# ── Route to page ──────────────────────────────────────────────────────
if page.startswith("1"):
    from pages import p01_executive_summary as mod
    mod.render(dff)
elif page.startswith("2"):
    from pages import p02_data_understanding as mod
    mod.render(dff)
elif page.startswith("3"):
    from pages import p03_data_cleaning as mod
    mod.render(dff)
elif page.startswith("4"):
    from pages import p04_eda_sales_performance as mod
    mod.render(dff)
elif page.startswith("5"):
    from pages import p05_eda_employee_manager as mod
    mod.render(dff)
elif page.startswith("6"):
    from pages import p06_correlation as mod
    mod.render(dff)
elif page.startswith("7"):
    from pages import p07_crosstab as mod
    mod.render(dff)
elif page.startswith("8"):
    from pages import p08_diagnostic as mod
    mod.render(dff)
elif page.startswith("9"):
    from pages import p09_insights_recommendations as mod
    mod.render(dff)

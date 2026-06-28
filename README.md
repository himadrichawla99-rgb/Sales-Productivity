# 📊 Sales Productivity Decline — Post-Restructuring Analytics Dashboard

A professional end-to-end data analytics project built for an MBA Data Analytics coursework assignment.
Analyses the human capital factors driving sales productivity decline after a major organisational restructuring.

---

## 🎯 Business Problem

A B2B sales organisation completed a major restructuring in Year 2, resulting in:
- Quota attainment dropping from **88.4% → 67.5%** (−23.8pp)
- Monthly revenue declining ~**25%** per employee
- Only **42.7%** of employees recovering to near pre-restructure performance by Year 3

**Objective:** Identify which human capital factors most predict sales productivity recovery
and provide leadership with evidence-based recommendations.

---

## 🗂️ Project Structure

```
sales_productivity_analytics/
├── app.py                          # Main Streamlit entry point
├── data.csv                        # Synthetic dataset (1,100 rows × 145 cols)
├── requirements.txt
├── README.md
├── pages/
│   ├── p01_executive_summary.py    # KPI cards, headline metrics, problem statement
│   ├── p02_data_understanding.py   # Variable classification, schema, descriptive stats
│   ├── p03_data_cleaning.py        # Cleaning decisions, outlier treatment, transformation log
│   ├── p04_eda_sales_performance.py # Sales performance EDA + restructuring impact
│   ├── p05_eda_employee_manager.py  # Employee characteristics, manager, training, engagement
│   ├── p06_correlation.py          # Correlation matrix + business interpretation
│   ├── p07_crosstab.py             # Cross-tabulation analysis by all key dimensions
│   ├── p08_diagnostic.py           # Root cause analysis, feature importance, diagnostics
│   └── p09_insights_recommendations.py  # Key insights + strategic recommendations
└── utils/
    ├── data_loader.py              # Cached data loading + variable classification constants
    └── chart_helpers.py            # Shared Plotly styling + KPI card helpers
```

---

## 🚀 Running the Dashboard

### Local

```bash
# 1. Clone or download the project
cd sales_productivity_analytics

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the dashboard
streamlit run app.py
```

Dashboard opens at `http://localhost:8501`

### Streamlit Cloud Deployment

1. Push to a GitHub repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repo, set `app.py` as the entry point
4. Deploy — no additional configuration required

---

## 📦 Dataset

- **1,100 employee records** across 3 years (pre/during/post restructuring)
- **145 columns** across 10 blocks:
  - Original readable variables (EDA-ready)
  - Ordinal encoded (`_Enc` suffix)
  - One-hot encoded (`OHE_` prefix)
  - Scaled (`_Scaled` suffix): StandardScaler, RobustScaler, MinMaxScaler
  - Log-transformed (`_Log` suffix): revenue/pipeline variables

### Key Variable Groups

| Group | Key Variables |
|-------|--------------|
| Productivity Outcomes | Attainment Y1/Y2/Y3, Recovery_Delta, Recovered_Binary |
| Engagement | Engagement_Composite, Q_Motivated, Q_Clarity_Targets, Q_Intent_to_Stay |
| Manager Variables | Mgr_Instability_Index, Mgr_Changes_Post_Restructure, Q14_Mgr_Knows_Territory |
| Training | Training_Hours_Total, Training_Ratio, Q21_Training_Prepared_Me |
| CRM Metrics | Monthly Revenue Y1/Y2/Y3, Win_Rate, Deals_Closed, Pipeline_Value |
| Restructuring | Territory_Change, Same_Team_Post_Restructure, Total_Changes_Count |

---

## 📊 Dashboard Pages

| Page | Content |
|------|---------|
| Executive Summary | KPI cards, 3-year trend, recovery overview, problem statement |
| Data Understanding | Variable classification, group descriptions, descriptive statistics |
| Data Cleaning | Cleaning decisions documented with visual evidence |
| EDA — Sales Performance | Attainment/revenue/deal trends + restructuring impact charts |
| EDA — People & Engagement | Employee characteristics, manager, training, engagement analysis |
| Correlation Analysis | Full heatmap + top correlations + business interpretation table |
| Cross-tabulation | Recovery rates by region, role, territory, manager changes, engagement |
| Diagnostic Analytics | Random Forest feature importance + 5 root-cause investigations |
| Insights & Recommendations | 8 ranked insights + 8 strategic recommendations + executive summary |

---

## 🔑 Key Findings

1. **Engagement** is the #1 predictor of recovery (r=+0.53 with Y3 attainment)
2. **Manager instability** — 3+ changes post-restructure → 33pp lower attainment
3. **Territory reassignment** has a multi-year revenue impact — still not recovered by Y3
4. **Cumulative disruption** is non-linear — 6+ changes → <20% recovery rate
5. **Restructure-specific training** drives 2× recovery rate vs generic training

---

## 📋 Analytics Techniques Used

- Descriptive statistics & EDA (histograms, box plots, scatter plots, bar charts)
- Correlation analysis (Pearson r, correlation matrix)
- Cross-tabulation analysis
- Random Forest feature importance (diagnostic)
- Log transformation, Winsorisation, StandardScaler, RobustScaler, MinMaxScaler
- Ordinal Encoding, One-Hot Encoding

---

## 👤 Author

MBA Data Analytics Project  
SP Jain School of Global Management — GMBA February 2026 Cohort

---

## 📝 Note on Data

The dataset is entirely synthetic, generated using `numpy` and `scipy` with 5 latent segments
built into the generative process to ensure realistic, analytically meaningful patterns.
All figures are illustrative and do not represent any real organisation.

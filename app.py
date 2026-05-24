import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# 1. Page Configuration & Title
st.set_page_config(page_title="Enterprise Dashboard", layout="wide")
st.title("📈 SME Institutional Performance & Health Cockpit")

# 2. Sidebar Filters
sme_options = [
    "☕ Artisan Brews Cafe (Retail/Food)",
    "💻 CloudDesk Solutions (B2B SaaS)",
    "📦 TrendThreads Wear (E-Commerce)",
    "🔨 Apex Builders Ltd (Construction)"
]
selected_sme = st.sidebar.selectbox("🎯 Select an SME to Audit", sme_options)
st.sidebar.markdown("---")
st.sidebar.info("💡 **Tip:** Notice how the operational charts and risk parameters fully adjust to the selected industry business type.")

st.subheader(f"Financial Profile: {selected_sme}")

# 3. Dynamic Multi-KPI Metric Database Assignment
if "Artisan Brews" in selected_sme:
    # Financials
    margin, margin_delta = "18.4%", "+1.2%"
    liquidity, liq_delta = "1.2", "-0.1"
    runway, run_delta = "4.5 Mos", "+0.5"
    # Acquisition & Burn
    cac, cac_delta = "$12", "-$2"
    ltv_cac, ltv_delta = "4.1:1", "+0.3"
    burn, burn_delta = "$4,200", "-$350"
    # Operations (New!)
    inv_turn, inv_delta = "14.2x", "+1.1x"
    rev_emp, rev_emp_delta = "$45k", "+$2k"
    churn, churn_delta = "8.4%", "-1.2%"
    seed_val = 1
elif "CloudDesk" in selected_sme:
    margin, margin_delta = "72.1%", "+4.5%"
    liquidity, liq_delta = "3.4", "+0.8"
    runway, run_delta = "24.0 Mos", "+2.1"
    cac, cac_delta = "$350", "-$45"
    ltv_cac, ltv_delta = "5.5:1", "+1.2"
    burn, burn_delta = "$18,500", "+$1,200"
    inv_turn, inv_delta = "N/A", "0.0"
    rev_emp, rev_emp_delta = "$165k", "+$12k"
    churn, churn_delta = "2.1%", "-0.4%"
    seed_val = 2
elif "TrendThreads" in selected_sme:
    margin, margin_delta = "42.5%", "-2.3%"
    liquidity, liq_delta = "1.8", "0.0"
    runway, run_delta = "8.2 Mos", "-1.1"
    cac, cac_delta = "$45", "+$8"
    ltv_cac, ltv_delta = "2.8:1", "-0.4"
    burn, burn_delta = "$9,100", "-$150"
    inv_turn, inv_delta = "4.8x", "-0.6x"
    rev_emp, rev_emp_delta = "$92k", "-$4k"
    churn, churn_delta = "12.1%", "+2.5%"
    seed_val = 3
else:
    margin, margin_delta = "22.0%", "+0.5%"
    liquidity, liq_delta = "0.9", "-0.3"
    runway, run_delta = "3.1 Mos", "-0.4"
    cac, cac_delta = "$1,200", "+$150"
    ltv_cac, ltv_delta = "3.2:1", "+0.1"
    burn, burn_delta = "$14,000", "+$2,200"
    inv_turn, inv_delta = "2.1x", "+0.2x"
    rev_emp, rev_emp_delta = "$110k", "+$5k"
    churn, churn_delta = "4.0%", "0.0%"
    seed_val = 4

# 4. KPI Grid Layout (3 Rows of 3 Columns)
st.markdown("#### 💰 1. Capital & Liquidity Health")
r1_c1, r1_c2, r1_c3 = st.columns(3)
r1_c1.metric(label="Gross Profit Margin", value=margin, delta=margin_delta)
r1_c2.metric(label="Current Liquidity Ratio", value=liquidity, delta=liq_delta)
r1_c3.metric(label="Estimated Cash Runway", value=runway, delta=run_delta)

st.markdown("#### 📈 2. Marketing & Growth Efficiency")
r2_c1, r2_c2, r2_c3 = st.columns(3)
r2_c1.metric(label="Customer Acquisition Cost (CAC)", value=cac, delta=cac_delta, delta_color="inverse")
r2_c2.metric(label="LTV to CAC Ratio", value=ltv_cac, delta=ltv_delta)
r2_c3.metric(label="Monthly Net Burn Rate", value=burn, delta=burn_delta, delta_color="inverse")

st.markdown("#### ⚙️ 3. Unit Operations & Retention")
r3_c1, r3_c2, r3_c3 = st.columns(3)
r3_c1.metric(label="Inventory Turnover Ratio", value=inv_turn, delta=inv_delta)
r3_c2.metric(label="Revenue Per Employee", value=rev_emp, delta=rev_emp_delta)
r3_c3.metric(label="Customer Churn Rate", value=churn, delta=churn_delta, delta_color="inverse")

st.write("---")

# 5. Multi-Chart Generation (Two Charts Side-by-Side)
st.markdown("### 📊 Operational & Structural Visual Analytics")
chart_col1, chart_col2 = st.columns(2)

# Chart Data Engine Setup
np.random.seed(seed_val)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
base_revenue = 60000 if "CloudDesk" in selected_sme else 25000

# Chart 1 Data: Cash flow trend lines
inflow_data = list(base_revenue + np.random.randint(-4000, 10000, size=12).cumsum())
outflow_data = list((base_revenue * 0.75) + np.random.randint(-2000, 5000, size=12).cumsum())

df_lines = pd.DataFrame({
    "Month": months * 2,
    "Amount ($)": inflow_data + outflow_data,
    "Financial Flow": ["Inflow/Revenue"] * 12 + ["Outflow/Expenses"] * 12
})

# Chart 2 Data: Revenue Composition Bar Chart
categories = ["Product/Core", "Service/Support", "Contract Upgrades", "Ad-hoc Retail"]
revenue_split = np.random.randint(15000, 45000, size=4)
df_bars = pd.DataFrame({
    "Revenue Stream": categories,
    "Generated Value ($)": revenue_split
})

# Render Chart 1 in Column 1 (Line Chart)
with chart_col1:
    fig_line = px.line(
        df_lines, 
        x="Month", 
        y="Amount ($)", 
        color="Financial Flow", 
        title="12-Month Net Capital Runway Tracking", 
        markers=True, 
        template="plotly_white"
    )
    st.plotly_chart(fig_line, use_container_width=True)

# Render Chart 2 in Column 2 (Bar Chart)
with chart_col2:
    fig_bar = px.bar(
        df_bars, 
        x="Revenue Stream", 
        y="Generated Value ($)", 
        color="Revenue Stream",
        title="Revenue Breakdowns by Business Channel", 
        template="plotly_white"
    )
    st.plotly_chart(fig_bar, use_container_width=True)

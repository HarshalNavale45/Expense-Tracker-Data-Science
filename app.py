import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os

# Set page configuration - must be the first Streamlit command
st.set_page_config(
    page_title="Expense Intelligence API",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Look & Animations
st.markdown("""
<style>
    /* Dynamic Moving Dark Gradient Background */
    .stApp {
        background: linear-gradient(-45deg, #0E1117, #1A1C33, #0B0F19, #1F102B);
        background-size: 400% 400%;
        animation: gradientBG 15s ease infinite;
        color: #FFFFFF;
    }

    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* Waterfall Slide-In Animation for Elements */
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(40px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .block-container .element-container {
        animation: fadeInUp 0.8s cubic-bezier(0.25, 1, 0.5, 1) forwards;
        opacity: 0;
    }
    
    /* Stagger the animations */
    .block-container .element-container:nth-child(1) { animation-delay: 0.1s; }
    .block-container .element-container:nth-child(2) { animation-delay: 0.2s; }
    .block-container .element-container:nth-child(3) { animation-delay: 0.3s; }
    .block-container .element-container:nth-child(4) { animation-delay: 0.4s; }
    
    /* Center text headers */
    h1, h2, h3 {
        color: #F0F2F6;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    /* Metrics Box Styling (Glassmorphism look) */
    div[data-testid="metric-container"] {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 5% 5% 5% 10%;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        backdrop-filter: blur(10px);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    
    /* Neon Glowing Hover Effect on Metrics */
    div[data-testid="metric-container"]:hover {
        transform: translateY(-8px) scale(1.05);
        box-shadow: 0 0 20px rgba(0, 255, 127, 0.5), 0 0 40px rgba(0, 255, 127, 0.3);
        background: rgba(255, 255, 255, 0.1);
        border-color: rgba(0, 255, 127, 0.8);
    }
    
    /* Animated Gradient Title */
    .gradient-text {
        background: linear-gradient(270deg, #FF4B4B, #FF1493, #00BFFF, #00FF7F);
        background-size: 400% 400%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: gradient-animation 4s ease infinite;
        text-align: center;
    }

    @keyframes gradient-animation {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }

    /* Customize Sidebar */
    [data-testid="stSidebar"] {
        background-color: #1A1C33;
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }
</style>
""", unsafe_allow_html=True)

# Function to load data
@st.cache_data
def load_data():
    dataset_path = 'data/cleaned_expenses.csv'
    if not os.path.exists(dataset_path):
        return None
    df = pd.read_csv(dataset_path)
    df['Date'] = pd.to_datetime(df['Date'])
    return df

st.markdown("<h1 class='gradient-text'>💸 Financial Intelligence Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #b0b0b0; font-size: 18px;'>Monitor your expenses, uncover spending habits, and track your financial health.</p>", unsafe_allow_html=True)

# Try to load the premium generated banner image
try:
    st.image("images/banner.png", use_container_width=True)
except Exception:
    pass

df = load_data()

if df is None:
    st.warning("⚠️ Data not found! Please run `python src/generate_data.py` and `python src/preprocess.py` to generate the dataset.")
    st.stop()

# ----------------- SIDEBAR FILTERS -----------------
st.sidebar.header("🔍 Intelligent Filters")

# Budget setup for Advanced metrics
st.sidebar.markdown("### 🎯 Goals")
monthly_budget = st.sidebar.number_input("Set Global Budget Target (₹)", min_value=10000, value=250000, step=10000)

st.sidebar.markdown("---")
# Date Range Filter
min_date, max_date = df['Date'].min().date(), df['Date'].max().date()
date_range = st.sidebar.date_input("Select Date Range", value=[min_date, max_date], min_value=min_date, max_value=max_date)

if len(date_range) == 2:
    start_date, end_date = date_range
    mask = (df['Date'].dt.date >= start_date) & (df['Date'].dt.date <= end_date)
    filtered_df = df.loc[mask]
else:
    filtered_df = df

st.sidebar.markdown("---")
all_categories = filtered_df['Category'].unique()
selected_categories = st.sidebar.multiselect("Select Categories to Analyze", options=all_categories, default=all_categories)
filtered_df = filtered_df[filtered_df['Category'].isin(selected_categories)]

type_filter = st.sidebar.selectbox("Transaction Type", options=["All", "Expense", "Income"])
if type_filter != "All":
    filtered_df = filtered_df[filtered_df['Type'] == type_filter]

# ----------------- KPI METRICS -----------------
st.markdown("### 🏆 High-Level Metrics")
col1, col2, col3, col4 = st.columns(4)

total_income = filtered_df[filtered_df['Type'] == 'Income']['Amount'].sum()
total_expense = filtered_df[filtered_df['Type'] == 'Expense']['Amount'].sum()
net_savings = total_income - total_expense
savings_rate = (net_savings / total_income * 100) if total_income > 0 else 0

col1.metric("Total Income", f"₹{total_income:,.2f}")
col2.metric("Total Expenses", f"₹{total_expense:,.2f}", delta=f"{total_expense - monthly_budget:,.2f} vs Target", delta_color="inverse")
col3.metric("Net Savings", f"₹{net_savings:,.2f}", delta=f"{savings_rate:.1f}% Margin")
col4.metric("Avg transaction", f"₹{filtered_df['Amount'].mean():,.2f}")

st.markdown("---")

# ----------------- ADVANCED TABS -----------------
tab1, tab2, tab3 = st.tabs(["📊 Core Overview", "🌌 Deep Analytics", "🤖 AI & Security Insights"])

with tab1:
    st.markdown("### 📈 Operations & Budgets")
    col_t1, col_t2 = st.columns([2, 1])

    with col_t1:
        # Monthly Trends (Line Chart)
        trend_df = filtered_df.groupby(['YearMonth', 'Type'])['Amount'].sum().reset_index()
        trend_df = trend_df.sort_values(by='YearMonth')
        fig_trend = px.line(
            trend_df, x="YearMonth", y="Amount", color='Type', 
            markers=True, title="Income vs Expense Growth Trajectory",
            color_discrete_map={"Income": "#00FF7F", "Expense": "#FF4B4B"}
        )
        fig_trend.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font_color='white')
        st.plotly_chart(fig_trend, use_container_width=True)

    with col_t2:
        # Budget Utilization Gauge Chart
        fig_gauge = go.Figure(go.Indicator(
            mode = "gauge+number+delta",
            value = total_expense,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Budget Utilization", 'font': {'size': 20, 'color': 'white'}},
            delta = {'reference': monthly_budget, 'increasing': {'color': "#FF4B4B"}, 'decreasing': {'color': "#00FF7F"}},
            gauge = {
                'axis': {'range': [None, monthly_budget * 1.5], 'tickwidth': 1, 'tickcolor': "white"},
                'bar': {'color': "rgba(255, 255, 255, 0.4)"},
                'bgcolor': "rgba(0,0,0,0)",
                'borderwidth': 2,
                'bordercolor': "gray",
                'steps': [
                    {'range': [0, monthly_budget * 0.75], 'color': "rgba(0, 255, 127, 0.5)"},
                    {'range': [monthly_budget * 0.75, monthly_budget], 'color': "rgba(255, 165, 0, 0.5)"},
                    {'range': [monthly_budget, monthly_budget * 1.5], 'color': "rgba(255, 75, 75, 0.5)"}],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': monthly_budget}
            }
        ))
        fig_gauge.update_layout(paper_bgcolor='rgba(0,0,0,0)', font_color='white', margin=dict(l=20, r=20, t=50, b=20))
        st.plotly_chart(fig_gauge, use_container_width=True)

with tab2:
    st.markdown("### 🌌 Advanced Structural Analysis")
    col_adv1, col_adv2 = st.columns(2)

    expense_data = filtered_df[filtered_df['Type'] == 'Expense']

    with col_adv1:
        st.markdown("#### 🗺️ Categorical Treemap")
        if not expense_data.empty:
            treemap_data = expense_data.groupby(['Category', 'Description'])['Amount'].sum().reset_index()
            fig_tree = px.treemap(
                treemap_data, path=[px.Constant("All Spend"), 'Category', 'Description'], 
                values='Amount', color='Amount', hover_data=['Amount'], color_continuous_scale='Rainbow'
            )
            fig_tree.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font_color='white', margin=dict(t=30, l=0, r=0, b=0))
            st.plotly_chart(fig_tree, use_container_width=True)
        else:
            st.info("No expense data available.")

    with col_adv2:
        st.markdown("#### 🫧 Volatility Bubble Plot")
        if not expense_data.empty:
            fig_bubble = px.scatter(
                expense_data, x="Date", y="Amount", size="Amount", color="Category",
                hover_name="Description", size_max=45, color_discrete_sequence=px.colors.qualitative.Bold
            )
            fig_bubble.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font_color='white', margin=dict(t=30, l=0, r=0, b=0))
            st.plotly_chart(fig_bubble, use_container_width=True)
        else:
            st.info("No expense data available.")

    st.markdown("#### 🕸️ Spending Radial Footprint")
    if not expense_data.empty:
        polar_data = expense_data.groupby('Category')['Amount'].sum().reset_index()
        fig_polar = px.line_polar(polar_data, r='Amount', theta='Category', line_close=True, color_discrete_sequence=['#FF1493'])
        fig_polar.update_traces(fill='toself', fillcolor='rgba(255, 20, 147, 0.4)')
        fig_polar.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, color="rgba(255,255,255,0.3)", gridcolor="rgba(255,255,255,0.2)"),
                angularaxis=dict(color="white", gridcolor="rgba(255,255,255,0.2)")
            ),
            plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font_color='white', margin=dict(t=30, b=30)
        )
        st.plotly_chart(fig_polar, use_container_width=True)

with tab3:
    st.markdown("### 🤖 Predictive Analytics & Algorithmic Anomaly Detection")
    col_ai1, col_ai2 = st.columns(2)
    
    with col_ai1:
        st.markdown("#### 🔮 30-Day Expense Forecast (Linear Regression)")
        if not expense_data.empty and len(expense_data['YearMonth'].unique()) > 2:
            # Aggregate monthly expenses
            monthly_exp = expense_data.groupby('YearMonth')['Amount'].sum().reset_index()
            monthly_exp['Month_Index'] = np.arange(len(monthly_exp))
            
            # Simple Linear Regression (Polyfit degree 1)
            z = np.polyfit(monthly_exp['Month_Index'], monthly_exp['Amount'], 1)
            p = np.poly1d(z)
            
            # Predict next month
            next_month_idx = len(monthly_exp)
            forecast_val = p(next_month_idx)
            
            # Plot
            fig_forecast = go.Figure()
            fig_forecast.add_trace(go.Scatter(x=monthly_exp['YearMonth'], y=monthly_exp['Amount'], mode='lines+markers', name='Actual Spend', line=dict(color='#00BFFF', width=3)))
            # Add trendline
            fig_forecast.add_trace(go.Scatter(x=monthly_exp['YearMonth'], y=p(monthly_exp['Month_Index']), mode='lines', name='Trendline', line=dict(color='yellow', width=2, dash='dash')))
            
            # Append next month (Mock label for illustration)
            next_label = "Next Month"
            fig_forecast.add_trace(go.Scatter(x=[monthly_exp['YearMonth'].iloc[-1], next_label], y=[p(next_month_idx-1), forecast_val], mode='lines+markers', name='Forecast', line=dict(color='#FF4B4B', width=3, dash='dot'), marker=dict(size=10)))
            
            fig_forecast.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font_color='white')
            st.plotly_chart(fig_forecast, use_container_width=True)
            
            st.info(f"💡 Based on linear trajectory, projected spend for next month is **₹{forecast_val:,.2f}**.")
        else:
            st.warning("Not enough chronological data to build a trend forecast model.")

    with col_ai2:
        st.markdown("#### 🚨 Outlier Detection (Z-Score Algorithm)")
        if not expense_data.empty:
            # Z-Score Calculation Logic
            mean_exp = expense_data['Amount'].mean()
            std_exp = expense_data['Amount'].std()
            expense_data = expense_data.copy()
            expense_data['Z_Score'] = (expense_data['Amount'] - mean_exp) / std_exp
            
            # Filter Anomalies (Z-score > 2.0 or < -2.0)
            anomalies = expense_data[abs(expense_data['Z_Score']) > 2.0].sort_values(by='Z_Score', ascending=False)
            
            if not anomalies.empty:
                st.error(f"⚠️ **{len(anomalies)}** unusually high/low transactions detected crossing the anomaly threshold!")
                
                # Format table nicely
                anomalies_display = anomalies[['Date', 'Category', 'Description', 'Amount', 'Z_Score']].copy()
                anomalies_display['Date'] = anomalies_display['Date'].dt.date
                anomalies_display['Amount'] = anomalies_display['Amount'].apply(lambda x: f"₹{x:,.2f}")
                anomalies_display['Z_Score'] = anomalies_display['Z_Score'].apply(lambda x: f"{x:.2f} σ")
                
                st.dataframe(anomalies_display, use_container_width=True, hide_index=True)
            else:
                st.success("✅ Financial behavior is stable. No severe statistical anomalies detected in this period.")

# ----------------- RAW DATA EXPANDER -----------------
st.markdown("---")
with st.expander("📂 Access Enterprise Data Warehouse (Raw Tables)"):
    st.dataframe(filtered_df.sort_values(by='Date', ascending=False), use_container_width=True)

st.markdown("<p style='text-align: center; color: gray; margin-top: 50px;'>Engineered with Advanced Machine Learning & Statistical Techniques • Placement Ready</p>", unsafe_allow_html=True)

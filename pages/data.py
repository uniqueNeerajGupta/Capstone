import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# -----------------------
# PAGE CONFIG
# -----------------------
st.set_page_config(
    page_title="🏠 Property Data Analysis",
    page_icon="🏘️",
    layout="wide"
)

# -----------------------
# LOGIN VALIDATION
# -----------------------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠️ Please login from the main page to access this section.")
    st.stop()

# -----------------------
# LOAD DATA
# -----------------------
df = pd.read_csv('/Users/yogeshgupta/Desktop/gurgaon_properties_missing_value_imputation.csv', index_col=0)

# Convert numeric columns
num_cols = [
    'price','price_per_sqft','bedRoom','bathroom','built_up_area',
    'study room','servant room','store room','pooja room','others',
    'furnishing_type','luxury_score'
]
for c in num_cols:
    df[c] = pd.to_numeric(df[c], errors='coerce')

# -----------------------
# PAGE TITLE
# -----------------------
st.markdown(
    """
    <h1 style='text-align:center; color:#1E90FF;'>🏙️ Gurgaon Real Estate Data Insights</h1>
    <p style='text-align:center; color:gray;'>Explore property trends, prices, and luxury patterns across different sectors.</p>
    <hr>
    """,
    unsafe_allow_html=True
)

# -----------------------
# SIDEBAR FILTERS
# -----------------------
st.sidebar.header("🔍 Filter Data")
selected_sector = st.sidebar.selectbox("Select Sector", df['sector'].dropna().unique())
filtered_df = df[df['sector'] == selected_sector]

# -----------------------
# KPI METRICS
# -----------------------
st.subheader(f"📊 Summary Metrics for {selected_sector}")
col1, col2, col3 = st.columns(3)
col1.metric("💰 Average Price", f"₹{filtered_df['price'].mean():,.0f} cr")
col2.metric("📏 Avg. Built-up Area", f"{filtered_df['built_up_area'].mean():,.0f} sqft")
col3.metric("💵 Price per Sqft", f"₹{filtered_df['price_per_sqft'].mean():,.0f}")

st.markdown("---")

# -----------------------
# VISUALIZATIONS
# -----------------------
sector_avg = df.groupby('sector')['price'].mean().reset_index()
fig1 = px.bar(
    sector_avg.sort_values(by='price', ascending=False),
    x='sector', y='price', color='price',
    color_continuous_scale='Blues',
    title="🏙️ Average Property Price by Sector"
)

fig2 = px.scatter(
    df, x='built_up_area', y='price_per_sqft',
    color='sector', size='price', hover_name='society',
    title="📏 Built-up Area vs Price per Sqft",
    opacity=0.7
)

fig3 = px.box(
    df, x='bedRoom', y='price', color='bedRoom',
    title="🛏️ Bedroom Count vs Price Distribution"
)

fig4 = px.histogram(
    df, x='luxury_score', color='sector', nbins=30,
    title="💎 Luxury Score Distribution by Sector"
)

fig5 = px.box(
    df, x='furnishing_type', y='price', color='furnishing_type',
    title="🪑 Furnishing Type vs Price"
)

# -----------------------
# TABS LAYOUT
# -----------------------
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🏙️ Sector Insights",
    "🏠 Property Features",
    "💎 Luxury Trends",
    "🧩 Feature vs Price",
    "📈 Correlation Heatmap"
])

with tab1:
    st.plotly_chart(fig1, use_container_width=True, key="avg_price_sector")
    st.plotly_chart(fig2, use_container_width=True, key="builtup_vs_price")

with tab2:
    st.plotly_chart(fig3, use_container_width=True, key="bedroom_vs_price")
    st.plotly_chart(fig5, use_container_width=True, key="furnishing_vs_price")

with tab3:
    st.plotly_chart(fig4, use_container_width=True, key="luxury_distribution")

with tab4:
    st.subheader("📊 Compare Feature vs Price")

    selected_feature = st.selectbox(
        "Select feature to compare with price:",
        ['bedRoom','bathroom','built_up_area','study room',
         'servant room','store room','pooja room','others',
         'furnishing_type','luxury_score']
    )

    fig_price = px.box(df, x=selected_feature, y='price', color='sector',
                       title=f"💰 {selected_feature} vs Price")
    st.plotly_chart(fig_price, use_container_width=True)

    fig_pps = px.box(df, x=selected_feature, y='price_per_sqft', color='sector',
                     title=f"💵 {selected_feature} vs Price per Sqft")
    st.plotly_chart(fig_pps, use_container_width=True)

with tab5:
    st.subheader("💎 Correlation Between Numeric Features")
    corr = df[num_cols].corr()
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", ax=ax)
    st.pyplot(fig, clear_figure=True)

# -----------------------
# SIDEBAR EXTRA: TOP SECTORS
# -----------------------
st.sidebar.header("🏘️ Explore by Sector")
if st.sidebar.button("Show Top 5 Expensive Sectors"):
    top_sectors = df.groupby('sector')['price'].mean().sort_values(ascending=False).head(5).reset_index()
    fig_top = px.bar(
        top_sectors, x='sector', y='price', color='price',
        color_continuous_scale='YlOrRd',
        title="🔥 Top 5 Most Expensive Sectors"
    )
    st.plotly_chart(fig_top, use_container_width=True)

st.markdown("<hr><p style='text-align:center;color:gray;'>✨ Built with Streamlit & Plotly by Neeraj</p>", unsafe_allow_html=True)

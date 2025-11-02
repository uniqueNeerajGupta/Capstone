import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# -----------------------------------
# PAGE CONFIG
# -----------------------------------
st.set_page_config(page_title="🏙️ Real Estate Visualizer", page_icon="🏘️", layout="wide")

# -----------------------------------
# LOGIN CHECK
# -----------------------------------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠️ Please login from the main page to access this section.")
    st.stop()

# -----------------------------------
# DATA LOADING
# -----------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv('/Users/yogeshgupta/Desktop/data_viz1.csv', index_col=0)
    df_new = pd.read_csv('/Users/yogeshgupta/Desktop/gurgaon_properties_missing_value_imputation.csv', index_col=0)
    cols = ['price', 'price_per_sqft', 'built_up_area', 'latitude', 'longitude']
    for c in cols:
        df[c] = pd.to_numeric(df[c], errors='coerce')
    return df, df_new

df, df_new = load_data()

# -----------------------------------
# PAGE HEADER
# -----------------------------------
st.markdown("""
    <h1 style='text-align:center; color:#2E8B57;'>🏙️ Gurgaon Real Estate Dashboard</h1>
    <p style='text-align:center; color:gray; font-size:16px;'>
        Interactive visual insights into property prices, built-up areas, and location-based trends.
    </p>
    <hr style='border:1px solid #ccc;'>
""", unsafe_allow_html=True)

# -----------------------------------
# 1️⃣ Average Prices by Sector
# -----------------------------------
st.markdown("### 📊 Average Property Metrics by Sector")

cols = ['price', 'price_per_sqft', 'built_up_area', 'latitude', 'longitude']
group_df = df.groupby('sector')[cols].mean().reset_index()

fig = px.scatter_mapbox(
    group_df,
    lat="latitude",
    lon="longitude",
    color="price_per_sqft",
    size="built_up_area",
    color_continuous_scale=px.colors.cyclical.IceFire,
    zoom=10,
    mapbox_style="open-street-map",
    hover_name="sector",
    hover_data={"price": True, "price_per_sqft": True, "built_up_area": True},
    title="💠 Average Price per Sqft by Sector"
)
st.plotly_chart(fig, use_container_width=True)

# -----------------------------------
# 2️⃣ Property Price Distribution
# -----------------------------------
st.markdown("### 💰 Property Price Distribution Across Gurgaon")

fig1 = px.scatter_mapbox(
    df,
    lat="latitude",
    lon="longitude",
    color="price",
    size="built_up_area",
    color_continuous_scale="Viridis",
    hover_name="sector",
    mapbox_style="open-street-map",
    zoom=10,
    title="💵 Price Distribution by Location"
)
st.plotly_chart(fig1, use_container_width=True)

st.markdown("""
<div style='background-color:#f8f9fa; padding:10px; border-radius:10px;'>
This interactive map visualizes **real estate prices** and **built-up areas** across different sectors.
Use the zoom and pan features to explore specific property clusters.
</div>
""", unsafe_allow_html=True)

# -----------------------------------
# 3️⃣ Heatmap of Price per Sqft
# -----------------------------------
st.markdown("### 🔥 Price Density Heatmap")

sector_avg = df.groupby('sector')[['price_per_sqft', 'latitude', 'longitude']].mean().reset_index()

fig2 = px.density_mapbox(
    sector_avg,
    lat='latitude',
    lon='longitude',
    z='price_per_sqft',
    radius=30,
    mapbox_style="carto-positron",
    color_continuous_scale="Portland",
    zoom=10,
    title="🌡️ Average Price per Sqft Heatmap"
)
st.plotly_chart(fig2, use_container_width=True)

# -----------------------------------
# 4️⃣ Raw Map
# -----------------------------------
st.markdown("### 🗺️ All Property Locations")
st.map(df)

# -----------------------------------
# FOOTER
# -----------------------------------
st.markdown("""
<hr style='border:1px solid #ddd;'>
<p style='text-align:center; color:gray;'>
✨ Designed by <b>Neeraj</b> | Data Visualizer for Gurgaon Real Estate
</p>
""", unsafe_allow_html=True)

# num_cols = [
#     'price','price_per_sqft','bedRoom','bathroom','built_up_area',
#     'study room','servant room','store room','pooja room','others',
#     'furnishing_type','luxury_score'
# ]
# for c in num_cols:
#     df[c] = pd.to_numeric(df[c], errors='coerce')

# st.title("📊 Real Estate Data Insights")
# # st.dataframe(df.head())
# sector_avg = df.groupby('sector')['price'].mean().reset_index()

# fig1 = px.bar(
#     sector_avg.sort_values(by='price', ascending=False),
#     x='sector', y='price',
#     color='price',
#     color_continuous_scale='Blues',
#     title="🏙️ Average Price by Sector"
# )
# st.plotly_chart(fig1, use_container_width=True)
# fig2 = px.scatter(
#     df,
#     x='built_up_area',
#     y='price_per_sqft',
#     color='sector',
#     size='price',
#     hover_name='society',
#     title="📏 Built-up Area vs Price per Sqft"
# )
# st.plotly_chart(fig2, use_container_width=True)
# fig2 = px.scatter(
#     df,
#     x='built_up_area',
#     y='price_per_sqft',
#     color='sector',
#     size='price',
#     hover_name='society',
#     title="📏 Built-up Area vs Price per Sqft"
# )
# st.plotly_chart(fig2, use_container_width=True)
# fig3 = px.box(
#     df,
#     x='bedRoom',
#     y='price',
#     color='bedRoom',
#     title="🛏️ Bedroom Count vs Price Distribution"
# )
# st.plotly_chart(fig3, use_container_width=True)
# fig4 = px.histogram(
#     df,
#     x='luxury_score',
#     color='sector',
#     nbins=30,
#     title="💎 Luxury Score Distribution by Sector"
# )
# st.plotly_chart(fig4, use_container_width=True)
# fig5 = px.box(
#     df,
#     x='furnishing_type',
#     y='price',
#     color='furnishing_type',
#     title="🪑 Furnishing Type vs Price"
# )
# st.plotly_chart(fig5, use_container_width=True)
# st.sidebar.header("🔎 Filters")

# selected_sector = st.sidebar.selectbox("Choose Sector", df['sector'].dropna().unique())
# filtered_df = df[df['sector'] == selected_sector]

# st.subheader(f"📊 Insights for {selected_sector}")
# st.metric("Average Price", f"₹{filtered_df['price'].mean():,.0f}")
# st.metric("Average Price/sqft", f"₹{filtered_df['price_per_sqft'].mean():,.0f}")
# st.metric("Average Built-up Area", f"{filtered_df['built_up_area'].mean():,.0f} sqft")
# tab1, tab2, tab3 = st.tabs(["🏙️ Sector Insights", "🏠 Property Features", "💎 Luxury Trends"])

# with tab1:
#     st.plotly_chart(fig1, use_container_width=True)
#     st.plotly_chart(fig2, use_container_width=True)

# with tab2:
#     st.plotly_chart(fig3, use_container_width=True)
#     st.plotly_chart(fig5, use_container_width=True)

# with tab3:
#     st.plotly_chart(fig4, use_container_width=True)

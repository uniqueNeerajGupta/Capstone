import streamlit as st
import pickle
import numpy as np
import pandas as pd

# -----------------------------------
# PAGE CONFIG
# -----------------------------------
st.set_page_config(page_title="🏡 Price Prediction", page_icon="💰", layout="centered")

# -----------------------------------
# LOGIN CHECK
# -----------------------------------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠️ Please login from the main page to access this section.")
    st.stop()

# -----------------------------------
# LOAD DATA
# -----------------------------------
with open('df.pkl', 'rb') as file:
    df = pickle.load(file)

with open('pipeline.pkl', 'rb') as file:
    pipeline = pickle.load(file)

# -----------------------------------
# PAGE HEADER
# -----------------------------------
st.markdown("""
    <h1 style='text-align:center; color:#0077b6;'>🏙️ Real Estate Price Predictor</h1>
    <p style='text-align:center; color:gray; font-size:16px;'>
        Enter property details below to predict its estimated market price.
    </p>
    <hr style='border:1px solid #ccc;'>
""", unsafe_allow_html=True)

# -----------------------------------
# INPUT FORM
# -----------------------------------
st.markdown("### 🧩 Enter Property Details")

with st.container():
    col1, col2 = st.columns(2)
    with col1:
        property_type = st.selectbox("🏠 Property Type", ['flat', 'house'])
        sector = st.selectbox("📍 Sector", sorted(df['sector'].unique().tolist()))
        bedRoom = float(st.selectbox("🛏️ Bedrooms", sorted(df['bedRoom'].unique().tolist())))
        bathroom = float(st.selectbox("🚿 Bathrooms", sorted(df['bathroom'].unique().tolist())))
        balcony = st.selectbox("🏖️ Balcony", sorted(df['balcony'].unique().tolist()))
        property_age = st.selectbox("⌛ Property Age", sorted(df['agePossession'].unique().tolist()))
    with col2:
        built_up_area = float(st.number_input("📐 Built-up Area (sq.ft.)", min_value=100.0, max_value=10000.0, value=500.0, step=50.0))
        servant_room = float(st.selectbox("🧹 Servant Room", [0.0, 1.0]))
        store_room = float(st.selectbox("📦 Store Room", [0.0, 1.0]))
        furishing_type = st.selectbox("🪑 Furnishing Type", [0.0, 1.0, 2.0])
        luxury_type = st.selectbox("💎 Luxury Type", sorted(df['luxury_category'].unique().tolist()))
        floor_category = st.selectbox("🏢 Floor Category", sorted(df['floor_category'].unique().tolist()))

# -----------------------------------
# PREDICT BUTTON
# -----------------------------------
st.markdown("<br>", unsafe_allow_html=True)
if st.button("🔮 Predict Price", use_container_width=True, type="primary"):

    data = [[property_type, sector, bedRoom, bathroom, balcony, property_age,
              built_up_area, servant_room, store_room, furishing_type,
              luxury_type, floor_category]]
    
    columns = ['property_type', 'sector', 'bedRoom', 'bathroom', 'balcony', 'agePossession',
               'built_up_area', 'servant room', 'store room', 'furnishing_type',
               'luxury_category', 'floor_category']
    
    input_df = pd.DataFrame(data, columns=columns)
    
    with st.expander("📋 View Input Data"):
        st.dataframe(input_df, use_container_width=True)

    # Predict
    prediction = pipeline.predict(input_df)
    predicted_price = np.expm1(prediction)[0]

    st.success(f"💰 **Predicted Price:** ₹ {predicted_price:,.2f}")

    st.markdown(f"""
    <div style='background-color:#f1f8f6; padding:15px; border-radius:10px; margin-top:10px;'>
        🏡 Based on the entered features, the estimated property value is <b>₹ {predicted_price:,.2f}</b>.
        <br>Use this prediction as a reference for market comparisons.
    </div>
    """, unsafe_allow_html=True)

# -----------------------------------
# FOOTER
# -----------------------------------
st.markdown("""
<hr style='border:1px solid #ddd;'>
<p style='text-align:center; color:gray;'>
✨ Designed by <b>Neeraj</b> | AI-Powered Real Estate Price Predictor
</p>
""", unsafe_allow_html=True)

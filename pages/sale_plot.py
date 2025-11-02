import streamlit as st

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠️ Please login from the main page to access this section.")
    st.stop()

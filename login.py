
import streamlit as st

st.set_page_config(page_title="Viz-Demo", layout="wide")

# Session state for login
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

def login_page():
    st.title("🔐 Login Page")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "neeraj" and password == "1234":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid username or password")

def home_redirect():
    st.title("🏠 Viz-Demo Home")
    st.info("Use the sidebar to navigate to pages like Data, Map, etc.")
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

if not st.session_state.logged_in:
    login_page()
else:
    home_redirect()

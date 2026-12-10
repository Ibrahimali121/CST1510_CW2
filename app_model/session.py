import streamlit as st
def init_session():
    """Make sure the three login Values exist"""
    if "logged_in"not in st.session_state:
        st.session_state["logged_in"]= False
        st.session_state["username"] = ""
        st.session_state["role"] = ""
def log_in(username, role):
    st.session_state["logged_in"] = True
    st.session_state["username"] = username
    st.session_state["role"] = role

def log_out():
    st.session_state["logged_in"] = False
    st.session_state["username"] = ""
    st.session_state["role"] = ""

def require_login():
    init_session()
    if not st.session_state.get("logged_in", False):
        st.warning("Please log in first: please go to the home page and log in.")
        st.stop()
    st.sidebar.write(f"Logged in as **{st.session_state['username']}**")
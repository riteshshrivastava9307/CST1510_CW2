import streamlit as st


def require_login():
    """Stop the page unless the user is logged in."""
    if not st.session_state.get("logged_in", False):
        st.warning("Please log in first: go to the Home page and log in.")
        st.stop()
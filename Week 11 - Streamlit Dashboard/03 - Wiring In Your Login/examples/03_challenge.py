import streamlit as st
import bcrypt

# In-memory user store (a real project would use the database)
if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


def register(username, password):
    if not username or not password:
        return False
    if username in st.session_state.users:
        return False
    st.session_state.users[username] = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    return True


def login(username, password):
    hashed = st.session_state.users.get(username)
    if hashed is None:
        return False
    return bcrypt.checkpw(password.encode(), hashed)


st.title("Topic 3 Challenge")

# --- Logged in: show the protected message and stop ---------------------
# Because st.stop() runs here, the forms below are never drawn.

if st.session_state.logged_in:
    st.success(f"Welcome, {st.session_state.username}! This is the protected message.")
    if st.button("Log out"):
        st.session_state.logged_in = False
        st.rerun()
    st.stop()

# --- Logged out: show both forms ---------------------------------------

with st.form("register_form"):
    st.subheader("Register")
    new_username = st.text_input("Choose a username")
    new_password = st.text_input("Choose a password", type="password")
    register_submitted = st.form_submit_button("Register")

if register_submitted:
    if register(new_username, new_password):
        st.success(f"Registered {new_username}. You can now log in.")
    else:
        st.error("Username is taken, or a field is empty.")

with st.form("login_form"):
    st.subheader("Log in")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    login_submitted = st.form_submit_button("Log in")

if login_submitted:
    if login(username, password):
        st.session_state.logged_in = True
        st.session_state.username = username
        st.rerun()
    else:
        st.error("Incorrect login.")
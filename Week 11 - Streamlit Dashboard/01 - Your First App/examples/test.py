"""
COMBINED STREAMLIT DASHBOARD
"""

import streamlit as st

# --- PART 1: YOUR FIRST APP ------------------------------------------

st.title("Ops Console")
st.header("Welcome")
st.write("This app monitors real repository data.")

# --- 2. Markdown works too ------------------------------------------

st.markdown("**Bold**, *italic*, and `code` all work here.")

# --- 3. st.write is the swiss-army display tool ----------------------

st.write("It handles text, numbers,")
st.write({"repos": 5, "flagged": 2})
st.write([1, 2, 3])

# --- 4. Every st.something() call draws one element -----------------

st.write("This line...")
st.write("...comes after the one above, on the page, exactly like the code.")

# --- 5. Same idea, three fields -------------------------------------

st.write("A dashboard someone can open without running any Python themselves.")
st.write("An incident console a non-technical colleague can actually use.")
st.write("A status page anyone on the team can check, not just you.")

# --- MY ADDITIONS ----------------------------------------------------

st.title("My Dashboard")
st.write("Created by Ritesh Shrivastava.")
st.write("I am learning to build interactive dashboards using Python and Streamlit.")

# --- PART 2: WIDGETS AND THE RERUN MODEL -----------------------------

st.divider()
st.title("Widgets and the Rerun Model")

# --- 1. Widgets return their current value ---------------------------

name = st.text_input("Your name")
count = st.slider("Threshold", 0, 100, 50)
choice = st.selectbox("Type", ["router", "switch", "access point"])

st.write("Welcome", name)
st.write(f"You picked: {choice}")
st.write(f"Threshold is {count}")

# --- 2. Moving a widget reruns the entire script ---------------------

if st.button("Scan now"):
    st.write("Scanning...")

# --- 3. Session state counter ----------------------------------------

if "total" not in st.session_state:
    st.session_state.total = 0

if st.button("Add one"):
    st.session_state.total += 1

st.write("Total clicks:", st.session_state.total)

# --- TRY IT ----------------------------------------------------------

check = st.checkbox("Task completed")
st.write("Checkbox checked:", check)

if "decrease" not in st.session_state:
    st.session_state.decrease = 10

if st.button("Decrease"):
    st.session_state.decrease -= 1

st.write("Remaining count:", st.session_state.decrease)

st.write("A normal variable resets during reruns, but st.session_state remembers its value.")
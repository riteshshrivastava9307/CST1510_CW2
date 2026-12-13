import streamlit as st

st.title("Topic 1 Challenge")

# Text input: its value is returned on every rerun
name = st.text_input("Your name")

# Counter that survives reruns
if "clicks" not in st.session_state:
    st.session_state.clicks = 0

# Button increases the counter
if st.button("Click me"):
    st.session_state.clicks += 1

st.write("Current input:", name)
st.write("Button clicks:", st.session_state.clicks)
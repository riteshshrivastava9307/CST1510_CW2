"""
YOUR FIRST APP
================
Not a script you run with `python` - a page you run with `streamlit run`.
Run:  streamlit run 01_your_first_app.py
"""

import streamlit as st

# --- 1. st.title, st.header, st.write - the basics ------------------

st.title("Ops Console")
st.header("Welcome")
st.write("This app monitors real repository data.")


# --- 2. Markdown works too ------------------------------------------

st.markdown("**Bold**, *italic*, and `code` all work here.")


# --- 3. st.write is the swiss-army display tool ----------------------
# It handles text, numbers, dicts, lists - almost anything - without you
# needing to pick a specific function.

st.write("It handles text, numbers,")
st.write({"repos": 5, "flagged": 2})
st.write([1, 2, 3])


# --- 4. Every st.something() call draws one element, top to bottom -------
# Your script runs like a normal Python file, start to finish - each line
# that calls streamlit adds one more thing to the page, in order.

st.write("This line...")
st.write("...comes after the one above, on the page, exactly like the code.")


# --- 5. Same idea, three fields ---------------------------------------------
# Same st.write() page, three audiences who never need to run any Python.

st.write("A dashboard someone can open without running any Python themselves.")  # AI / Data Science
st.write("An incident console a non-technical colleague can actually use.")       # Cyber Security
st.write("A status page anyone on the team can check, not just you.")              # IT


# --- TRY IT ------------------------------------------------------------------
# 1. Run this file with `streamlit run 01_your_first_app.py` and watch it
#    open in your browser.
# 2. Add your own st.title() and two st.write() calls below the existing ones.
# 3. Change some text and save the file - Streamlit offers to rerun. Try it.

# --- MY ADDITIONS ------------------------------------------------------------

st.title("My Dashboard")
st.write("Created by Ritesh Shrivastava.")
st.write("I am learning to build interactive dashboards using Python and Streamlit.")
# --- PART 2: WIDGETS AND THE RERUN MODEL -----------------------------

st.divider()
st.title("Widgets and the Rerun Model")

# 1. Widgets return their current value

name = st.text_input("Your name")
count = st.slider("Threshold", 0, 100, 50)
choice = st.selectbox("Type", ["router", "switch", "access point"])

st.write("Welcome", name)
st.write(f"You picked: {choice}")
st.write(f"Threshold is {count}")

# 2. Moving a widget reruns the entire script

if st.button("Scan now"):
    st.write("Scanning...")

# 3. Session state counter

if "total" not in st.session_state:
    st.session_state.total = 0

if st.button("Add one"):
    st.session_state.total += 1

st.write("Total clicks:", st.session_state.total)

# TRY IT

check = st.checkbox("Task completed")
st.write("Checkbox checked:", check)

if "decrease" not in st.session_state:
    st.session_state.decrease = 10

if st.button("Decrease"):
    st.session_state.decrease -= 1

st.write("Remaining count:", st.session_state.decrease)

st.write("A normal variable resets during reruns, but st.session_state remembers its value.")


# --- PART 3: DISPLAYING DATA -----------------------------------------

st.divider()
st.title("Displaying Data")

import pandas as pd

df = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby"],
    "open_issues": [12, 3, 0],
    "status": ["WARNING", "OK", "OK"],
})

# 1. Interactive DataFrame

st.subheader("Interactive DataFrame")
st.dataframe(df)

# 2. Static table

st.subheader("Static Table")
st.table(df.head(2))

# 3. Metric

st.metric("Devices online", 11, delta=-1)

# 4. Status messages

st.success("All systems normal")
st.warning("1 device needs attention")
st.error("Firewall unreachable")

# TRY IT

my_df = pd.DataFrame({
    "device": ["Router", "Switch", "Laptop"],
    "issues": [0, 2, 5]
})

st.subheader("My DataFrame")
st.dataframe(my_df)

flagged_count = len(my_df[my_df["issues"] > 0])

st.metric("Flagged devices", flagged_count)

if flagged_count == 0:
    st.success("No flagged devices")
else:
    st.warning("Some devices need attention")


# --- PART 4: INPUT WIDGETS AND FILTERING -----------------------------

st.divider()
st.title("Input Widgets and Filtering")

df = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby", "Router-B"],
    "type": ["router", "switch", "access point", "router"],
    "open_issues": [12, 3, 0, 45],
})

# 1. Selectbox

options = ["all"] + sorted(df["type"].unique())
chosen_type = st.selectbox("Filter by Type", options)

# 2. Filter the DataFrame

if chosen_type != "all":
    filtered = df[df["type"] == chosen_type]
else:
    filtered = df

st.dataframe(filtered)
st.metric("Showing", len(filtered))

# 3. Slider

threshold = st.slider("Minimum open issues", 0, 50, 0)
above_threshold = df[df["open_issues"] >= threshold]

st.write(f"{len(above_threshold)} device(s) with {threshold}+ open issues")

# 4. Checkbox

show_only_flagged = st.checkbox("Show only devices with issues")

if show_only_flagged:
    st.dataframe(df[df["open_issues"] > 0])
else:
    st.dataframe(df)

# 5. Additional examples

survey_df = pd.DataFrame({
    "category": ["bug", "feature", "bug"],
    "score": [2, 5, 3]
})

chosen_category = st.selectbox(
    "Category",
    ["all"] + sorted(survey_df["category"].unique())
)

category_filtered = survey_df if chosen_category == "all" else survey_df[
    survey_df["category"] == chosen_category
]

st.metric("Average score", category_filtered["score"].mean())

incidents_df = pd.DataFrame({
    "ip": ["10.0.0.5", "10.0.0.9"],
    "severity": ["high", "low"]
})

chosen_severity = st.selectbox(
    "Severity",
    ["all"] + sorted(incidents_df["severity"].unique())
)

severity_filtered = incidents_df if chosen_severity == "all" else incidents_df[
    incidents_df["severity"] == chosen_severity
]

st.dataframe(severity_filtered)

# TRY IT

search_name = st.text_input("Search device name")

if search_name:
    st.dataframe(
        df[df["name"].str.contains(search_name, case=False)]
    )

st.write(
    "Selectbox options come from the DataFrame so they update automatically when the data changes."
)


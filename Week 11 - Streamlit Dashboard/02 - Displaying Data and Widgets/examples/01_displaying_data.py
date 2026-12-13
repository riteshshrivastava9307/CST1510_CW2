import streamlit as st
import pandas as pd
# --- TRY IT ------------------------------------------------------------------

# 1. Build a small DataFrame of your own and display it with st.dataframe().

my_df = pd.DataFrame({
    "device": ["Firewall-1", "Router-B", "AP-Office", "Switch-2"],
    "open_issues": [0, 5, 0, 2],
})

st.dataframe(my_df)


# 2. Show a metric for how many rows are flagged in your DataFrame.

flagged_count = (my_df["open_issues"] > 0).sum()

st.metric("Flagged devices", flagged_count)


# 3. Report the flagged count with the right status message.

if flagged_count == 0:
    st.success("All systems normal")
else:
    st.warning(f"{flagged_count} device(s) need attention")
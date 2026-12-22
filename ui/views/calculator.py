import streamlit as st

from api_client import get_metrics

st.header("Monthly savings")
costs = {row["config"]: row["cost_per_1000"] for row in get_metrics()}
if "baseline" not in costs or len(costs) < 2:
    st.write("Run the baseline and one other experiment first.")
    st.stop()

requests = st.number_input("Requests per month", 1000, 10_000_000, 100_000, step=1000)
chosen = st.selectbox("Configuration", [c for c in costs if c != "baseline"])
before = costs["baseline"] * requests / 1000
after = costs[chosen] * requests / 1000
a, b, c = st.columns(3)
a.metric("Baseline", f"${before:,.2f}")
b.metric("Optimised", f"${after:,.2f}")
c.metric("Saved", f"${before - after:,.2f}")

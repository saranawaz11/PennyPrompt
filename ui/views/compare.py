import streamlit as st

from api_client import BASELINE, OPTIONS, run_ticket
from receipt import show_receipt

st.header("Baseline against optimised")
text = st.text_area("Customer message", "I want to cancel my order.")
chosen = st.multiselect("Optimisations", list(OPTIONS), default=list(OPTIONS),
                        format_func=OPTIONS.get)

if st.button("Compare", type="primary", disabled=not text.strip()):
    before = run_ticket(text, BASELINE)
    after = run_ticket(text, {key: key in chosen for key in OPTIONS})
    for column, title, result in zip(st.columns(2), ["Baseline", "Optimised"], [before, after]):
        with column:
            st.subheader(title)
            show_receipt(result)
            st.write(result["reply"])
    if before["cost_usd"]:
        saved = 1 - after["cost_usd"] / before["cost_usd"]
        st.metric("Cost saved on this ticket", f"{saved:.0%}")

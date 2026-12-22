import streamlit as st

from api_client import OPTIONS, run_ticket
from receipt import show_receipt

st.header("Try a ticket")
left, right = st.columns([3, 2], gap="large")

with left:
    text = st.text_area("Customer message", "Where is my order? It was due Monday.", height=140)
    st.write("Optimisations")
    config = {key: st.toggle(label, value=True, key=key) for key, label in OPTIONS.items()}
    if st.button("Run ticket", type="primary", disabled=not text.strip()):
        st.session_state["last"] = run_ticket(text, config)

with right:
    result = st.session_state.get("last")
    if result:
        show_receipt(result)
        st.write(f'**Category:** {result["category"]}')
        st.info(result["reply"])
    else:
        st.write("Run a ticket to see its reply and what it cost.")

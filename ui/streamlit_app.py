import streamlit as st

st.set_page_config(page_title="PennyPrompt", page_icon="🌿", layout="wide")

st.sidebar.title("PennyPrompt")
st.sidebar.caption("Same answers, smaller bill.")
demo = st.sidebar.toggle("Demo mode", value=st.session_state.get("demo", True),
                         help="Uses made-up sample data so the UI runs without the backend.")
st.session_state["demo"] = demo
if demo:
    st.sidebar.warning("Sample data, not real results.")

st.navigation([
    st.Page("views/playground.py", title="Playground", default=True),
    st.Page("views/compare.py", title="Compare"),
    st.Page("views/dashboard.py", title="Dashboard"),
    st.Page("views/calculator.py", title="Calculator"),
]).run()

import pandas as pd
import streamlit as st

from api_client import get_metrics

st.header("Cost and quality")
data = pd.DataFrame(get_metrics())
if data.empty or "baseline" not in set(data["config"]):
    st.write("Run the baseline experiment first, then come back here.")
    st.stop()

base = data.set_index("config").loc["baseline"]
chosen = st.selectbox("Compare with baseline", [c for c in data["config"] if c != "baseline"])
if chosen:
    row = data.set_index("config").loc[chosen]
    a, b, c = st.columns(3)
    a.metric("Cost per 1,000", f'${row.cost_per_1000:.2f}',
             f'{row.cost_per_1000 / base.cost_per_1000 - 1:.0%}', delta_color="inverse")
    b.metric("Accuracy", f'{row.accuracy:.0%}',
             f'{(row.accuracy - base.accuracy) * 100:+.1f} points')
    c.metric("Reply score", f'{row.reply_score:.1f} / 5',
             f'{row.reply_score - base.reply_score:+.1f}')

st.subheader("Cost per 1,000 requests (USD)")
st.bar_chart(data, x="config", y="cost_per_1000", horizontal=True)
st.dataframe(data, hide_index=True)
st.download_button("Download CSV", data.to_csv(index=False), "leanify_results.csv")

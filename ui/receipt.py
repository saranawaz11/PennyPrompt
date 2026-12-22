import streamlit as st


def show_receipt(result: dict):
    """One request, itemised like a till receipt."""
    lines = [
        ("Model", result["model"]),
        ("Input tokens", result["input_tokens"]),
        ("Cached tokens", result["cached_tokens"]),
        ("Output tokens", result["output_tokens"]),
        ("Cache hit", result["cache_hit"] or "none"),
        ("Time", f'{result["latency_ms"]} ms'),
    ]
    body = "\n".join(f"{name:<16}{value!s:>18}" for name, value in lines)
    total = f'{"Total":<16}{"$" + format(result["cost_usd"], ".5f"):>18}'
    st.code(f"{body}\n{'-' * 34}\n{total}", language=None)

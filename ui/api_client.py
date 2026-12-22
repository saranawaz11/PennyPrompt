import os

import httpx
import streamlit as st

API_URL = os.getenv("PENNYPROMPT_API_URL", "http://localhost:8000")
OPTIONS = {
    "short_prompt": "Short prompt",
    "routing": "Model routing",
    "exact_cache": "Exact cache",
    "semantic_cache": "Semantic cache",
    "prompt_cache": "Prompt cache",
}
BASELINE = {key: False for key in OPTIONS}


def _request(method: str, path: str, **kwargs):
    try:
        response = httpx.request(method, f"{API_URL}{path}", timeout=60, **kwargs)
        response.raise_for_status()
        return response.json()
    except httpx.HTTPError as error:
        st.error(f"Could not reach the API at {API_URL}. Start the backend or turn on demo mode. ({error})")
        st.stop()


def run_ticket(text: str, config: dict) -> dict:
    if not st.session_state.get("demo", True):
        return _request("POST", "/tickets", json={"text": text, "config": config})
    lean = any(config.values())
    return {
        "category": "order_status",
        "reply": "Thanks for reaching out. I’m checking your order and will update you shortly.",
        "model": "cheap-model" if config["routing"] else "strong-model",
        "input_tokens": 420 if config["short_prompt"] else 1500,
        "cached_tokens": 0,
        "output_tokens": 90 if lean else 220,
        "cost_usd": 0.0009 if lean else 0.0078,
        "latency_ms": 700 if lean else 1900,
        "cache_hit": None,
    }


def get_metrics() -> list[dict]:
    if not st.session_state.get("demo", True):
        return _request("GET", "/metrics")["configs"]
    rows = [("baseline", 7.80, .92, 4.4, 2400, 0, 0),
            ("short_prompt", 4.90, .91, 4.3, 1900, 0, 0),
            ("routing", 3.60, .90, 4.2, 2100, 0, .65),
            ("combined", 1.70, .90, 4.2, 1500, .22, .65)]
    keys = ["config", "cost_per_1000", "accuracy", "reply_score",
            "p95_latency_ms", "cache_hit_rate", "cheap_share"]
    return [dict(zip(keys, row)) for row in rows]

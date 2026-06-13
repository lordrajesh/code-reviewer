import streamlit as st
import requests

BACKEND_URL = "http://localhost:8000"

st.set_page_config(page_title="Code Reviewer", page_icon="🔍", layout="wide")
st.title("🔍 Local Code Reviewer")
st.caption("Powered by qwen3-coder:30b — 100% local, no internet, no API key")

language = st.selectbox("Language:", ["python", "javascript", "typescript", "sql", "java", "go"])

code = st.text_area("Paste code to review OR describe a problem to solve:", height=300, placeholder="def my_function():\n    pass\n\n--- OR ---\n\nWrite a Python function that finds duplicates in a list")

if st.button("Go", type="primary") and code:
    with st.spinner("Reviewing locally... (may take a minute)"):
        response = requests.post(
            f"{BACKEND_URL}/review",
            json={"code": code, "language": language},
            timeout=300
        )
        result = response.json()

    st.subheader("Review")
    st.markdown(result.get("review"))
    st.caption(f"Model: {result.get('model_used')} | Language: {result.get('language')}")
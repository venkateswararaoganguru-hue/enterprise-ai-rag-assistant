import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import streamlit as st
from app.agents import run_agent

st.set_page_config(page_title="Enterprise AI Assistant", page_icon="🤖")
st.title("Enterprise AI Knowledge Assistant")
st.caption("Demo only: use public or synthetic documents. No access controls are implemented.")
question = st.text_input("Ask a question about your sample knowledge base")
if st.button("Ask", type="primary"):
    if not question.strip():
        st.warning("Enter a question first.")
    else:
        try:
            with st.spinner("Retrieving evidence..."):
                result = run_agent(question)
            st.write(result["answer"])
            st.caption(f"Routed to: {result['agent']}")
            st.subheader("Retrieved sources")
            for item in result["sources"]:
                st.write(f"[{item['id']}] {item['source']}" + (f" (page {item['page']})" if item['page'] else ""))
        except Exception as exc:
            st.error(f"Request failed: {exc}")

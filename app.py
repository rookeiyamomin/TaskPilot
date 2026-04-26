import streamlit as st
from agent import run_agent

st.title("TaskPilot — Autonomous AI Task Agent")
st.caption("Powered by LangGraph + GPT-4o-mini")

task = st.text_area("What task should the agent do?",
    placeholder="e.g. Draft an apology email to John and save it to output.txt")

if st.button("Run Agent"):
    if task.strip():
        with st.spinner("Agent is working..."):
            result = run_agent(task)
        st.success("Done!")
        st.text_area("Agent output:", value=result, height=300)
    else:
        st.warning("Please enter a task first.")
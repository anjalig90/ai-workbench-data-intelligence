import time
import streamlit as st
from engine import chat
from productivity import PROMPTS,messages,report

st.title("Productivity Studio")
st.caption("Reusable AI workflows for analysts and business professionals")
task=st.selectbox("Choose a workflow",list(PROMPTS))
st.code(PROMPTS[task],language=None)
context=st.text_area("Provide non-sensitive context, code or verified findings",height=220,max_chars=20000)
model=st.text_input("Installed Ollama model","qwen2.5:1.5b")
if st.button("Generate draft",disabled=not context.strip()):
    st.session_state.pop("productivity_output",None)
    try:
        start=time.perf_counter()
        answer=chat(messages(task,context),model)
        st.session_state.productivity_output=(task,context,answer,model,time.perf_counter()-start)
    except Exception as e:
        st.error(f"Local model unavailable: {e}")
if "productivity_output" in st.session_state:
    title,evidence,answer,used_model,elapsed=st.session_state.productivity_output
    st.subheader(title)
    st.caption(f"Model: {used_model} | Response time: {elapsed:.2f}s | Review required")
    st.markdown(answer)
    st.download_button("Download draft with source context",report(title,evidence,answer),"ai-draft.md","text/markdown")

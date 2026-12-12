import time
import streamlit as st
from engine import chat

st.title("Model Playground")
st.caption("Compare two locally installed models using the same prompt. No automatic accuracy claims.")
prompt=st.text_area("Test prompt",max_chars=4000)
left=st.text_input("Model A","qwen2.5:1.5b")
right=st.text_input("Model B","llama3.2:1b")
if st.button("Compare models",disabled=not prompt.strip()):
    for col,model in zip(st.columns(2),[left,right]):
        with col:
            st.subheader(model)
            try:
                start=time.perf_counter()
                answer=chat([{"role":"user","content":prompt}],model)
                st.metric("Elapsed seconds",round(time.perf_counter()-start,2))
                st.write(answer)
            except Exception as e: st.error(f"Model unavailable: {e}")
    st.info("Timing includes local model loading and generation. Compare correctness manually.")

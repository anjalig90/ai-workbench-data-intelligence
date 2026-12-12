import streamlit as st
import pandas as pd
from pathlib import Path
import urllib.request
import json

st.set_page_config(page_title="AI Workbench",page_icon="✦",layout="wide")
st.title("✦ AI Workbench")
st.caption("Conversational AI · Business intelligence · Professional productivity")
try:
    key=st.secrets.get("GROQ_API_KEY","")
    model=st.secrets.get("GROQ_MODEL","llama-3.1-8b-instant")
except Exception:
    key=""
    model="llama-3.1-8b-instant"
def generate(messages):
    if not key: raise ValueError("Live AI is not configured. Add GROQ_API_KEY in Streamlit Secrets.")
    req=urllib.request.Request("https://api.groq.com/openai/v1/chat/completions",data=json.dumps({"model":model,"messages":messages,"max_tokens":500}).encode(),headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=45) as response:
        return json.load(response)["choices"][0]["message"]["content"]
mode=st.sidebar.radio("Workspace",["AI Chat","AI Data Analyst","SQL Assistant","Python Assistant","Writing Assistant","AI Evaluation"])
st.sidebar.caption("Public demo · Do not enter confidential information. AI requests are sent to an external provider.")
st.sidebar.caption("Live AI configured" if key else "Live AI not configured")
df=pd.read_csv(Path(__file__).parent.parent/"samples/sales.csv")
if mode=="AI Data Analyst":
    st.subheader("Business performance")
    st.metric("Total sales",f"${df.sales.sum():,.0f}")
    st.bar_chart(df.groupby("region").sales.sum())
    st.dataframe(df,hide_index=True)
    st.caption("Synthetic sample data; metrics computed directly.")
    q=st.text_input("Ask about sample sales")
    if st.button("Analyze",disabled=not(key and q.strip())):
        try: st.write(generate([{"role":"system","content":"Use only supplied sample data. Do not invent numbers."},{"role":"user","content":df.to_csv(index=False)+"\n"+q[:2000]}]))
        except Exception: st.error("AI request unavailable. Check configuration or free-tier limits.")
elif mode=="AI Evaluation":
    st.subheader("Model evaluation")
    st.write("Recorded local integration result: 4700 dollars. Expected: 4700. Page citation missing.")
    st.markdown("[Verified test logs](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/runs/48910488627)")
    if st.button("Run live numeric check",disabled=not key):
        try:
            a=generate([{"role":"user","content":"Given total sales of 4700 dollars, state total sales."}])
            st.write(a)
            st.write("Expected number present:", "4700" in a.replace(",",""))
        except Exception: st.error("AI request unavailable.")
else:
    st.subheader(mode)
    histories=st.session_state.setdefault("histories",{})
    if st.sidebar.button("New conversation"): histories.pop(mode,None)
    history=histories.setdefault(mode,[])
    for m in history:
        with st.chat_message(m["role"]): st.markdown(m["content"])
    if not key: st.info("Live chat requires the deployment owner to configure a free API key.")
    if q:=st.chat_input("Ask a question",disabled=not key):
        history.append({"role":"user","content":q[:2000]})
        with st.chat_message("user"): st.write(q[:2000])
        with st.chat_message("assistant"):
            try:
                a=generate([{"role":"system","content":"You are a helpful "+mode+". Acknowledge uncertainty; never claim to execute code."}]+history[-8:])
                st.markdown(a)
                history.append({"role":"assistant","content":a})
            except Exception: st.error("AI request unavailable. Check configuration or free-tier limits.")
st.sidebar.markdown("[Full local application and PDF RAG](https://github.com/anjalig90/ai-workbench-data-intelligence)")

import streamlit as st
import pandas as pd
from pathlib import Path
st.set_page_config(page_title="AI Workbench",page_icon="✦",layout="wide")
st.title("✦ AI Workbench")
st.caption("Generative AI · Conversational analytics · Intelligent productivity")
st.sidebar.caption("Portfolio edition | No live AI API, uploads or arbitrary SQL")
mode=st.sidebar.radio("Explore",["Overview","AI Chat","Data Analyst","Document Intelligence","Productivity","Evaluation","Architecture"])
root=Path(__file__).parent.parent
df=pd.read_csv(root/"samples/sales.csv")
if mode=="Overview":
    st.subheader("An evidence-first AI workspace")
    st.write("Explore interactive sample analytics and verified local AI experiments. Run the full application locally for unrestricted personal questions.")
    a,b,c=st.columns(3)
    a.metric("Integration tests","12/12")
    b.metric("Local UI smoke tests","6/6")
    c.metric("Sample sales",f"${df.sales.sum():,.0f}")
    st.info("Public showcase: no live inference. Recorded outputs are explicitly labeled.")
elif mode=="AI Chat":
    st.subheader("Recorded model demonstration")
    with st.chat_message("user"): st.write("What were total sales?")
    with st.chat_message("assistant"): st.write("4700 dollars.")
    st.caption("Actual recorded Qwen 2.5 1.5B response from integration testing; not live chat.")
    st.warning("The answer omitted its page citation.")
elif mode=="Data Analyst":
    st.subheader("Interactive sample analytics")
    region=st.selectbox("Region",["All"]+sorted(df.region.unique().tolist()))
    data=df if region=="All" else df[df.region==region]
    st.metric("Sales",f"${data.sales.sum():,.0f}")
    st.bar_chart(data.groupby("region").sales.sum())
    st.dataframe(data,hide_index=True)
    st.download_button("Download filtered report",data.to_csv(index=False),"sales.csv")
    st.caption("Synthetic data; calculations executed with Pandas.")
elif mode=="Document Intelligence":
    st.subheader("Verified PDF retrieval")
    st.write("Question: What were total sales?")
    st.success("Page 1: Total sales were 4700 dollars.")
    st.write("Recorded cosine similarity: 0.7541 for both NumPy and ChromaDB retrieval.")
    st.caption("Synthetic two-page PDF test. Similarity is not confidence; no public uploads.")
elif mode=="Productivity":
    st.subheader("Prompt library")
    prompt=st.selectbox("Template",["Explain SQL joins with an example.","Summarize the supplied KPI evidence without inventing facts.","Draft a professional business email using supplied context.","Explain a Python function step by step."])
    st.code(prompt,language=None)
    st.caption("Reusable prompts for the local application; no generated response in this showcase.")
elif mode=="Evaluation":
    st.subheader("Verified engineering evidence")
    st.table(pd.DataFrame([["Automated tests","12/12 passed"],["Local workspace smoke tests","6/6 passed"],["Numeric model example","Correct"],["Model page citation","Missing"],["PDF retrieval","Passed"],["ChromaDB retrieval","Passed"]],columns=["Test","Recorded result"]))
    st.markdown("[Integration logs](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/runs/48910488627) · [Vector validation](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/runs/48911055150)")
else:
    st.subheader("Architecture")
    st.code("Local Streamlit → Python → Ollama LLM\n                     → DuckDB / Pandas\n                     → PDF / LangChain / ChromaDB",language=None)
    st.write("The public showcase is isolated from local inference and accepts no uploads or arbitrary queries.")
st.sidebar.markdown("[Source code and local setup](https://github.com/anjalig90/ai-workbench-data-intelligence)")

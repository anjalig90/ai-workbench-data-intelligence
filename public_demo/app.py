import streamlit as st
import pandas as pd
from pathlib import Path
st.set_page_config(page_title="AI Workbench | Portfolio Demo",page_icon="✦",layout="wide")
st.title("✦ AI Workbench")
st.caption("Generative AI · Conversational analytics · Evidence-first reporting")
st.info("Public demonstration: deterministic sample analytics, not live LLM inference. The full local application supports Ollama and document RAG.")
df=pd.read_csv(Path(__file__).parent.parent/"samples/sales.csv")
question=st.selectbox("Explore a business question",["Total sales","Sales by region","Sales by month","Data quality"])
if question=="Total sales":
    st.metric("Total sales",f"${df.sales.sum():,.0f}")
    st.code("SELECT SUM(sales) FROM uploaded_data",language="sql")
elif question=="Sales by region":
    st.bar_chart(df.groupby("region").sales.sum())
    st.code("SELECT region, SUM(sales) FROM uploaded_data GROUP BY region",language="sql")
elif question=="Sales by month":
    st.line_chart(df.groupby("month").sales.sum())
    st.code("SELECT month, SUM(sales) FROM uploaded_data GROUP BY month",language="sql")
else:
    st.json({"rows":len(df),"missing_cells":int(df.isna().sum().sum()),"duplicates":int(df.duplicated().sum())})
st.caption("Displayed SQL is illustrative; demo calculations are executed using Pandas.")
with st.expander("Source data — synthetic"):
    st.dataframe(df)
st.download_button("Download sample data",df.to_csv(index=False),"sample.csv")
st.subheader("Full local application")
st.write("AI chat, PDF retrieval, reviewed SQL execution, productivity prompts, model comparison and evaluation.")
st.markdown("[Source code and installation guide](https://github.com/anjalig90/ai-workbench-data-intelligence)")

st.subheader("Verified AI example")
st.caption("Recorded output from GitHub integration testing, not a live response.")
with st.chat_message("user"):
    st.write("What were total sales?")
with st.chat_message("assistant"):
    st.write("4700 dollars.")
st.write("Model: Qwen 2.5 1.5B. Retrieved evidence: Total sales were 4700 dollars.")
st.warning("The recorded answer was numerically correct but omitted its page citation.")
st.markdown("[Inspect the actual integration test](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/runs/48910488627)")

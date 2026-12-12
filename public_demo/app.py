import streamlit as st
import pandas as pd
from pathlib import Path
st.set_page_config(page_title="AI Workbench",page_icon="✦",layout="wide")
st.title("✦ AI Workbench")
st.caption("Generative AI · Conversational analytics · Intelligent productivity")
st.sidebar.caption("Portfolio edition | No live AI API, uploads or arbitrary SQL")
mode=st.sidebar.radio("Explore",["Overview","AI Chat","Data Analyst","Document Intelligence","Productivity","Evaluation","Intelligent Search","Enterprise Analytics","Natural Language SQL","Forecasting","Anomaly Detection","Data Quality","Architecture"])
from intelligence import business_data, search, benchmark
from decision import query_business, forecast, anomalies, quality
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
    results_path=Path(__file__).parent/"retrieval_results.csv"
    if results_path.exists():
        measured=pd.read_csv(results_path)
        st.caption("Recorded CI benchmark: six labeled paraphrases, not live embedding inference.")
        summary=measured.groupby("method")[["top1","recall_at_3","reciprocal_rank","latency_ms"]].mean()
        st.dataframe(summary)
        st.bar_chart(summary[["top1","recall_at_3","reciprocal_rank"]])
        st.dataframe(measured)
    else:
        st.info("Measured semantic benchmark awaiting release validation.")
    st.table(pd.DataFrame([["Automated tests","12/12 passed"],["Local workspace smoke tests","6/6 passed"],["Numeric model example","Correct"],["Model page citation","Missing"],["PDF retrieval","Passed"],["ChromaDB retrieval","Passed"]],columns=["Test","Recorded result"]))
    st.markdown("[Integration logs](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/runs/48910488627) · [Vector validation](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/runs/48911055150)")
elif mode=="Intelligent Search":
    st.subheader("Interactive policy retrieval")
    st.caption("TF-IDF lexical retrieval over eight synthetic policies; not an LLM or semantic embedding search.")
    q=st.text_input("Search business policies")
    if q:
        hits=search(q)
        if not hits: st.info("No matching evidence.")
        for title,body,score in hits:
            st.markdown("**"+title+"**")
            st.write(body)
            st.caption(f"Cosine similarity: {score:.3f}")
    results=benchmark()
    st.metric("Illustrative retrieval top-1 accuracy",f"{results.correct.mean():.0%}")
    st.dataframe(results,hide_index=True)
elif mode=="Enterprise Analytics":
    st.subheader("Enterprise transaction intelligence")
    st.caption("12,000 reproducible synthetic transactions; not actual company performance.")
    data=business_data()
    regions=st.multiselect("Regions",sorted(data.region.unique()),default=sorted(data.region.unique()))
    categories=st.multiselect("Categories",sorted(data.category.unique()),default=sorted(data.category.unique()))
    data=data[data.region.isin(regions)&data.category.isin(categories)]
    a,b,c=st.columns(3)
    a.metric("Transactions",len(data))
    b.metric("Revenue",f"${data.revenue.sum():,.2f}")
    c.metric("Gross margin",f"${data.margin.sum():,.2f}")
    st.line_chart(data.groupby(data.date.dt.to_period("M").astype(str)).revenue.sum())
    st.dataframe(data.groupby("region")[["revenue","cost","margin"]].sum())
    st.download_button("Download filtered transactions",data.to_csv(index=False),"transactions.csv")
elif mode=="Natural Language SQL":
    st.subheader("Natural language to approved SQL")
    st.caption("TF-IDF intent matching, not generative SQL. Only five fixed query templates execute.")
    q=st.text_input("Business question",placeholder="Sales revenue by region")
    if q:
        sql,result,score=query_business(q,business_data())
        if sql is None: st.warning("No supported intent matched.")
        else:
            st.caption(f"Intent similarity: {score:.3f}; verify the selected query.")
            st.code(sql,language="sql")
            st.dataframe(result)
elif mode=="Forecasting":
    st.subheader("Revenue forecasting baseline comparison")
    st.caption("Synthetic daily revenue; rolling one-step forecasts over the final 30 days, not a 30-day future forecast.")
    results,errors=forecast(business_data())
    st.line_chart(results)
    st.dataframe(errors.rename("MAE"))
elif mode=="Anomaly Detection":
    st.subheader("Isolation Forest transaction screening")
    st.caption("Unsupervised ranking of unusual synthetic transactions, not confirmed fraud.")
    if st.button("Run anomaly screening"):
        st.dataframe(anomalies(business_data()))
elif mode=="Data Quality":
    st.subheader("Automated validation")
    st.caption("Checks on generated synthetic transactions.")
    st.dataframe(pd.DataFrame(list(quality(business_data()).items()),columns=["Rule","Failures"]))
else:
    st.subheader("Architecture")
    st.code("Local Streamlit → Python → Ollama LLM\n                     → DuckDB / Pandas\n                     → PDF / LangChain / ChromaDB",language=None)
    st.write("The public showcase is isolated from local inference and accepts no uploads or arbitrary queries.")
st.sidebar.markdown("[Source code and local setup](https://github.com/anjalig90/ai-workbench-data-intelligence)")

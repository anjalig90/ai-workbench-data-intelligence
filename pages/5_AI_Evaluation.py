import streamlit as st
st.title('AI Evaluation')
st.caption('Deterministic checks, not a general measure of LLM intelligence.')
try:
    from evaluation import evaluate_sql,citation_check
except ImportError:
    st.info('Install requirements-data.txt first.')
    st.stop()
if st.button('Run SQL benchmark'):
    rows=evaluate_sql()
    st.metric('Passed',f"{sum(r['passed'] for r in rows)}/{len(rows)}")
    st.dataframe(rows)
st.subheader('Citation consistency check')
answer=st.text_area('Model answer containing Page N citations')
pages=st.text_input('Retrieved page numbers','1,2')
if st.button('Check citations'):
    try:
        st.json(citation_check(answer,[{'page':int(p.strip())} for p in pages.split(',') if p.strip()]))
        st.caption('Page membership does not establish factual entailment.')
    except ValueError: st.error('Enter comma-separated integers.')

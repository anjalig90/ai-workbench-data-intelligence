import streamlit as st
import pandas as pd
import hashlib
from engine import chat,profile
try:
    from analytics import execute_query,sql_prompt
except ImportError:
    st.info('Install requirements-data.txt to enable this workspace.')
    st.stop()
st.title('AI Data Analyst')
st.caption('Upload data, generate SQL, review evidence and export results.')
upload=st.file_uploader('Non-sensitive CSV or XLSX',type=['csv','xlsx'])
if not upload: st.stop()
fingerprint=hashlib.sha256(upload.getvalue()).hexdigest()
if st.session_state.get('analyst_fingerprint')!=fingerprint:
    for key in ('analyst_sql','analyst_result','analyst_evidence'): st.session_state.pop(key,None)
    st.session_state.analyst_fingerprint=fingerprint
if upload.size>10*1024*1024:
    st.error('Maximum upload: 10 MB'); st.stop()
try:
    df=pd.read_csv(upload) if upload.name.lower().endswith('.csv') else pd.read_excel(upload,nrows=100001)
    if len(df)>100000: raise ValueError('Maximum 100,000 rows.')
except Exception as e:
    st.error(str(e)); st.stop()
for col,(name,value) in zip(st.columns(4),profile(df).items()):
    col.metric(name.replace('_',' ').title(),value)
with st.expander('Data preview and quality'):
    st.dataframe(df.head(100))
    st.dataframe(df.isna().sum().rename('Missing values'))
    st.dataframe(df.describe(include='all'))
question=st.text_input('Business question')
model=st.text_input('Installed Ollama model','qwen2.5:1.5b')
if st.button('Generate SQL',disabled=not question.strip()):
    try:
        st.session_state.analyst_sql=chat(sql_prompt(df,question),model).strip()
    except Exception as e: st.error(str(e))
sql=st.text_area('Review SQL before execution',key='analyst_sql',placeholder='SELECT COUNT(*) AS total_rows FROM uploaded_data')
if st.button('Execute reviewed SQL',disabled=not sql.strip()):
    try:
        result=execute_query(df,sql)
        st.session_state.analyst_result=result
        st.session_state.analyst_evidence=sql
    except Exception as e:
        st.session_state.pop('analyst_result',None)
        st.error(str(e))
if 'analyst_result' in st.session_state:
    result=st.session_state.analyst_result
    st.code(st.session_state.analyst_evidence,language='sql')
    st.dataframe(result)
    st.caption('Executed query output; capped at 1,000 rows. Review before interpretation.')
    st.download_button('Download query results',result.to_csv(index=False),'results.csv','text/csv')
    numeric=list(result.select_dtypes(include='number').columns)
    if numeric and len(result)>1:
        st.bar_chart(result[numeric])
    if st.button('Explain result with AI'):
        try:
            st.write(chat([{'role':'system','content':'Summarize supplied result rows only. Do not invent values or causal claims. Rows may be truncated.'},{'role':'user','content':result.head(20).to_csv(index=False)}],model))
        except Exception as e: st.error(str(e))

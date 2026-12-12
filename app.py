import streamlit as st
import pandas as pd
from engine import chat, profile
st.set_page_config(page_title='AI Workbench',page_icon='✦',layout='wide')
st.title('✦ AI Workbench')
st.caption('Local AI · Conversational analytics · Professional productivity')
mode=st.sidebar.radio('Workspace',['AI Chat','SQL Assistant','Writing Assistant','Data Explorer'])
model=st.sidebar.text_input('Installed Ollama model','qwen2.5:1.5b')
st.sidebar.caption('Local model. AI answers may contain errors.')
if 'histories' not in st.session_state: st.session_state.histories={}
if st.sidebar.button('New conversation'): st.session_state.histories.pop(mode,None)
if mode=='Data Explorer':
    upload=st.file_uploader('Upload a non-sensitive CSV',type=['csv'])
    if upload:
        try:
            if upload.size>10*1024*1024: raise ValueError('Maximum CSV size is 10 MB.')
            df=pd.read_csv(upload)
            metrics=profile(df)
            for col,(name,value) in zip(st.columns(4),metrics.items()): col.metric(name.replace('_',' ').title(),value)
            st.dataframe(df.head(100))
            st.bar_chart(df.isna().sum())
            numeric=df.select_dtypes(include='number')
            if not numeric.empty: st.dataframe(numeric.describe())
            st.caption('Metrics calculated directly from uploaded data.')
            if st.button('Explain quality metrics with AI'):
                st.write(chat([{'role':'system','content':'Explain supplied metrics only. Do not invent causes or values.'},{'role':'user','content':str(metrics)}],model))
        except Exception as e: st.error(str(e))
else:
    prompts={'AI Chat':'Be helpful and acknowledge uncertainty.','SQL Assistant':'Draft or explain SQL. Ask for schema. Never claim execution.','Writing Assistant':'Draft professional writing without inventing facts.'}
    history=st.session_state.histories.setdefault(mode,[])
    for message in history:
        with st.chat_message(message['role']): st.markdown(message['content'])
    if question:=st.chat_input('Ask a question'):
        history.append({'role':'user','content':question})
        with st.chat_message('user'): st.write(question)
        with st.chat_message('assistant'):
            try:
                with st.spinner('Generating locally…'):
                    answer=chat([{'role':'system','content':prompts[mode]}]+history[-12:],model)
                st.markdown(answer)
                history.append({'role':'assistant','content':answer})
            except Exception as e: st.error(f'Start Ollama and install the selected model. {e}')

import streamlit as st
from engine import chat
st.title('Document Intelligence')
st.caption('Local PDF retrieval with page-level evidence')
try:
    from rag import extract_chunks,retrieve,answer_messages
    from sentence_transformers import SentenceTransformer
except ImportError:
    st.info('Install requirements-rag.txt to enable document intelligence.')
    st.stop()

@st.cache_resource
def load_model():
    return SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')

upload=st.file_uploader('Upload a non-sensitive PDF',type=['pdf'])
backend=st.selectbox('Retrieval backend',['In-memory cosine','ChromaDB (optional)'])
question=st.text_input('Ask about the document')
model=st.text_input('Installed Ollama model','qwen2.5:1.5b')
if st.button('Find evidence and answer',disabled=not(upload and question.strip())):
    try:
        chunks=extract_chunks(upload.getvalue())
        if not chunks:
            st.warning('No extractable text. Scanned PDFs are not supported.')
            st.stop()
        with st.spinner('Retrieving relevant passages…'):
            if backend=='ChromaDB (optional)':
                from vector_store import retrieve_chroma
                evidence=retrieve_chroma(question,chunks,load_model())
            else:
                evidence=retrieve(question,chunks,load_model())
        for c in evidence:
            with st.expander(f"Page {c['page']} · similarity {c['score']:.2f}"):
                st.write(c['text'])
        st.caption('Similarity is not a confidence score. Review the passages.')
        try:
            answer=chat(answer_messages(question,evidence),model)
            st.write(answer)
            import re
            cited={int(n) for n in re.findall(r'\bpage\s+(\d+)',answer,re.I)}
            available={c['page'] for c in evidence}
            if not cited:
                st.warning('The model did not provide page citations. Verify the answer against the retrieved passages.')
            elif cited-available:
                st.warning(f'Unsupported page citations: {sorted(cited-available)}')
            else:
                st.caption('Cited pages match retrieved evidence. Factual support still requires review.')
        except Exception:
            st.warning('Evidence retrieved, but local Ollama inference is unavailable.')
    except Exception as e:
        st.error(str(e))

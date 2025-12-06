import streamlit as st
from rag_pipeline import run_query

st.set_page_config(page_title='Homeopathy Agentic RAG', layout='wide')

st.title('🏥 Homeopathy — Agentic RAG')

q = st.text_area('Enter case summary or question', height=200)
if st.button('Run'):
    if not q.strip():
        st.warning('Please enter a query')
    else:
        with st.spinner('Running agent...'):
            out = run_query(q)
        st.markdown('### 🔎 Model Output')
        st.code(out)

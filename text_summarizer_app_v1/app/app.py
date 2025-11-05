import streamlit as st
import pandas as pd
import os, sys
from pathlib import Path

# Ensure src in path
project_root = Path(__file__).resolve().parents[1]
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from summarize import summarize_text, summarize_batch

st.set_page_config(page_title='Neon Summarizer', layout='wide', page_icon='✍️')

# load css
def local_css(file_path):
    file_path = Path(file_path)
    if file_path.exists():
        with open(file_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    else:
        st.warning('Style file not found, continuing without custom CSS.')

local_css(Path(__file__).parent / 'static' / 'style.css')

st.markdown('<div class="header"><h1 class="title">NEON TEXT <span style="color:#b400ff">SUMMARIZE</span></h1><p class="sub">Futuristic Text Summarizer — T5 / BART (online)</p></div>', unsafe_allow_html=True)
st.markdown('<div style="height:8px"></div>', unsafe_allow_html=True)

col1, col2 = st.columns([1,2], gap='large')
with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('### ✍️ Enter Article or Upload CSV', unsafe_allow_html=True)
    text_input = st.text_area('Paste article text here', height=220)
    uploaded = st.file_uploader('Or upload CSV (with a "text" column)', type=['csv'])
    model_choice = st.selectbox('Choose model', ['t5-small', 'facebook/bart-large-cnn'])
    max_len = st.slider('Max summary length', 50, 300, 120)
    min_len = st.slider('Min summary length', 10, 120, 30)
    st.markdown('<div style="height:8px"></div>', unsafe_allow_html=True)
    if st.button('Summarize', key='single'):
        if uploaded is not None:
            try:
                df = pd.read_csv(uploaded)
                if 'text' not in df.columns:
                    st.error('CSV must have a column named "text".')
                else:
                    st.session_state['bulk'] = df['text'].tolist()
                    st.session_state['bulk_results'] = None
                    st.rerun()
            except Exception as e:
                st.error(f'Failed to read CSV: {e}')
        elif text_input.strip() == '':
            st.warning('Please enter text or upload a CSV.')
        else:
            st.session_state['single_text'] = text_input.strip()
            st.session_state['model_choice'] = model_choice
            st.session_state['max_len'] = max_len
            st.session_state['min_len'] = min_len
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('### 🧠 Summary', unsafe_allow_html=True)
    if 'single_text' in st.session_state and st.session_state['single_text']:
        txt = st.session_state['single_text']
        model_choice = st.session_state.get('model_choice', 't5-small')
        max_len = st.session_state.get('max_len', 120)
        min_len = st.session_state.get('min_len', 30)
        with st.spinner('Summarizing...'):
            try:
                summary = summarize_text(txt, model_name=model_choice, max_length=max_len, min_length=min_len)
            except Exception as e:
                st.error(f'Error during summarization: {e}')
                st.stop()
        st.markdown('<div class="result">', unsafe_allow_html=True)
        st.markdown('**Original:**', unsafe_allow_html=True)
        st.write(txt)
        st.markdown('**Summary:**', unsafe_allow_html=True)
        st.write(summary)
        st.markdown('</div>', unsafe_allow_html=True)
        st.download_button('Download Summary', summary, file_name='summary.txt', mime='text/plain')
    elif 'bulk' in st.session_state and st.session_state['bulk']:
        texts = st.session_state['bulk']
        st.markdown(f'Processing **{len(texts)}** articles...')
        with st.spinner('Summarizing batch...'):
            try:
                results = summarize_batch(texts, model_name=st.session_state.get('model_choice','t5-small'), max_length=st.session_state.get('max_len',120), min_length=st.session_state.get('min_len',30))
            except Exception as e:
                st.error(f'Error during batch summarization: {e}')
                st.stop()
        # show first 20
        for r in results[:20]:
            st.markdown('<div class="result">', unsafe_allow_html=True)
            st.markdown('**Original:**', unsafe_allow_html=True)
            st.write(r['text'][:500] + ('...' if len(r['text'])>500 else ''))
            st.markdown('**Summary:**', unsafe_allow_html=True)
            st.write(r['summary'])
            st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown('No summary yet — paste text or upload CSV and click **Summarize**.', unsafe_allow_html=True)

st.markdown('<div style="height:18px"></div>', unsafe_allow_html=True)
st.markdown('<div style="text-align:center; color:rgba(200,230,255,0.5)">Made with ❤️ by Syed Ahamed Ali</div>', unsafe_allow_html=True)

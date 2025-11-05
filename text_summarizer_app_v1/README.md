# Futuristic Text Summarizer App (T5-small / BART, online)

This is a Streamlit app that shortens articles using a Transformer-based summarization model (T5-small by default). The UI uses a dark neon theme with glowing effects. The model is downloaded from Hugging Face at runtime (online mode).

## Run locally
1. Install dependencies:
```
pip install -r requirements.txt
```

2. Run the Streamlit app:
```
streamlit run app/app.py
```

Notes:
- The first run downloads the summarization model from Hugging Face (internet required).
- For long articles, the app performs basic chunking and summarizes each chunk, then optionally combines results.

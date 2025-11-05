from transformers import pipeline
from functools import lru_cache

@lru_cache(maxsize=1)
def get_summarizer(model_name='t5-small'):
    try:
        summarizer = pipeline('summarization', model=model_name, tokenizer=model_name)
        return summarizer
    except Exception as e:
        raise RuntimeError(f'Failed to load summarization model: {e}')

def summarize_text(text, model_name='t5-small', max_length=150, min_length=30):
    summarizer = get_summarizer(model_name)
    prefix = 'summarize: ' if 't5' in model_name.lower() else ''
    try:
        input_text = prefix + text
        res = summarizer(input_text, max_length=max_length, min_length=min_length, do_sample=False)
        return res[0]['summary_text']
    except Exception as e:
        raise RuntimeError(f'Error during summarization: {e}')

def summarize_batch(texts, model_name='t5-small', max_length=150, min_length=30):
    summarizer = get_summarizer(model_name)
    results = []
    for t in texts:
        try:
            summary = summarize_text(t, model_name=model_name, max_length=max_length, min_length=min_length)
            results.append({'text': t, 'summary': summary})
        except Exception as e:
            results.append({'text': t, 'summary': f'ERROR: {e}'})
    return results

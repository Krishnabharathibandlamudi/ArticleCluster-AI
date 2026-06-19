from transformers import pipeline

summarizer = pipeline("summarization", framework="pt")

def summarize_cluster(texts):
    combined = " ".join(texts)[:2000]  # limit size
    summary = summarizer(combined, max_length=150, min_length=50, do_sample=False)
    return summary[0]['summary_text']
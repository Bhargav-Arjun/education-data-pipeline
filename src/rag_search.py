"""RAG experiment: semantic search over question-answer records using FAISS."""
import json

def load_records(path="data/clean.jsonl"):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]

# Encode questions with sentence-transformers, index with FAISS,
# retrieve nearest records for a user query, and pass them as context.

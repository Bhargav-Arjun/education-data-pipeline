import re
import pandas as pd

def clean_text(text):
    if text is None:
        return None
    text = re.sub(r"\s+", " ", str(text)).strip()
    return text or None

def clean_dataset(input_path, output_path):
    df = pd.read_json(input_path, lines=True)
    for col in ["question", "answer", "subject", "board", "source"]:
        if col in df.columns:
            df[col] = df[col].apply(clean_text)
    df = df.dropna(subset=["question", "answer"])
    before = len(df)
    df = df.drop_duplicates(subset=["question", "answer"])
    print(f"Before dedup: {before}, after dedup: {len(df)}")
    df.to_json(output_path, orient="records", lines=True, force_ascii=False)

if __name__ == "__main__":
    clean_dataset("data/raw.jsonl", "data/clean.jsonl")

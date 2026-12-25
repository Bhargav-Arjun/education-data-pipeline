import pandas as pd
from sklearn.model_selection import train_test_split

def split_dataset(input_path):
    df = pd.read_json(input_path, lines=True)
    train, test = train_test_split(df, test_size=0.2, random_state=42, shuffle=True)
    train.to_json("data/train.jsonl", orient="records", lines=True, force_ascii=False)
    test.to_json("data/test.jsonl", orient="records", lines=True, force_ascii=False)
    print(len(train), len(test))

if __name__ == "__main__":
    split_dataset("data/clean.jsonl")

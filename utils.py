import os
import glob
import json
import pandas as pd


def list_text_files(data_dir):
    patterns = ["**/*.txt", "**/*.md"]
    files = []
    for p in patterns:
        files.extend(glob.glob(os.path.join(data_dir, p), recursive=True))
    return sorted(files)


def read_text_file(path):
    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        return f.read()


def save_docstore(df, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    df.to_parquet(path, index=False)


def load_docstore(path):
    return pd.read_parquet(path)

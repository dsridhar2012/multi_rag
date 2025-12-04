"""
Build FAISS index from text files in DATA_DIR. Stores doc metadata and embeddings.
"""
import os
import numpy as np
import faiss
import pandas as pd
from tqdm import tqdm
from settings import SETTINGS
from utils import list_text_files, read_text_file, save_docstore
from embeddings_bge import embed


def chunk_text(text, chunk_size=800, overlap=100):
    words = text.split()
    if len(words) <= chunk_size:
        return [text]
    chunks = []
    i = 0
    while i < len(words):
        chunk = ' '.join(words[i:i+chunk_size])
        chunks.append(chunk)
        i += chunk_size - overlap
    return chunks


def build_index():
    data_dir = SETTINGS['DATA_DIR']
    files = list_text_files(data_dir)
    rows = []
    texts = []
    meta = []
    for f in tqdm(files, desc='Reading files'):
        txt = read_text_file(f)
        chunks = chunk_text(txt)
        for i, c in enumerate(chunks):
            texts.append(c)
            meta.append({'source': f, 'chunk_id': i})

    print(f'Embedding {len(texts)} chunks...')
    embeddings = embed(texts)
    dim = embeddings.shape[1]

    index = faiss.IndexFlatIP(dim)
    faiss.normalize_L2(embeddings)
    index.add(embeddings)

    os.makedirs(os.path.dirname(SETTINGS['INDEX_PATH']), exist_ok=True)
    faiss.write_index(index, SETTINGS['INDEX_PATH'])
    np.save(SETTINGS['EMBEDDINGS_PATH'], embeddings)

    df = pd.DataFrame(meta)
    df['text'] = texts
    save_docstore(df, SETTINGS['DOC_STORE'])

    print('Index built and saved')


if __name__ == '__main__':
    build_index()

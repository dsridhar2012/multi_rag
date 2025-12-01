"""
Embeddings loader: tries bge-large locally first, otherwise falls back to sentence-transformers.
"""
from typing import List
import numpy as np

try:
    # placeholder for a bge local wrapper if you have it installed
    from bge import BGE  # type: ignore
    HAVE_BGE = True
except Exception:
    HAVE_BGE = False


def get_embedder_fallback():
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer('all-mpnet-base-v2')
    def embed(texts: List[str]):
        arr = model.encode(texts, show_progress_bar=False, normalize_embeddings=True)
        return arr.astype('float32')
    return embed


if HAVE_BGE:
    emb = BGE(model_name='bge-large-en')
    def embed(texts: List[str]):
        arr = emb.encode(texts)
        return arr.astype('float32')
else:
    embed = get_embedder_fallback()


if __name__ == '__main__':
    print('Embedding module ready')

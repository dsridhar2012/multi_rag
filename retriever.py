"""
Simple retriever + reranker pipeline using FAISS and cosine similarity.
"""
import faiss
import numpy as np
import pandas as pd
from settings import SETTINGS
from embeddings_bge import embed


class Retriever:
    def __init__(self):
        self.index = faiss.read_index(SETTINGS['INDEX_PATH'])
        self.docstore = pd.read_parquet(SETTINGS['DOC_STORE'])
        self.embeddings = np.load(SETTINGS['EMBEDDINGS_PATH'])

    def retrieve(self, query, top_k=8):
        q_emb = embed([query])
        faiss.normalize_L2(q_emb)
        D, I = self.index.search(q_emb, top_k)
        results = []
        for idx, score in zip(I[0], D[0]):
            meta = self.docstore.iloc[idx].to_dict()
            results.append({'score': float(score), 'text': meta['text'], 'source': meta['source']})
        return results


if __name__ == '__main__':
    r = Retriever()
    print(r.retrieve('headache remedies', top_k=3))

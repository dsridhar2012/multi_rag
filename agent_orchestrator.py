"""
Agentic orchestrator: decomposes query, retrieves multiple contexts, asks LLM to reason and produce final answer.
"""
from retriever import Retriever
from local_llm import generate
from settings import SETTINGS


class AgenticRAG:
    def __init__(self):
        self.ret = Retriever()

    def build_prompt(self, query, contexts):
        header = 'You are a homeopathy clinical assistant. Using the contexts below, give top 2 remedies with brief reasoning. Be concise.'
        ctx_text = '\n\n---\n\n'.join([f"[source: {c['source']}]\n{c['text']}" for c in contexts])
        prompt = f"{header}\n\nQuery: {query}\n\nContexts:\n{ctx_text}\n\nAnswer:"
        return prompt

    def answer(self, query):
        # 1) retrieve
        contexts = self.ret.retrieve(query, top_k=SETTINGS.get('TOP_K', 8))[:SETTINGS.get('RE_RANK_K', 4)]
        prompt = self.build_prompt(query, contexts)
        out = generate(prompt, max_tokens=SETTINGS.get('LLM_MAX_TOKENS', 512), temp=SETTINGS.get('LLM_TEMP', 0.0))
        return out


if __name__ == '__main__':
    agent = AgenticRAG()
    print(agent.answer('Suggest top 2 remedies for chronic cough in elderly with cardiac history'))

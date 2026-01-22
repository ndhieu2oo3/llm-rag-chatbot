class Retriever:
    def __init__(self, embedder, store):
        self.embedder = embedder
        self.store = store

    def retrieve(self, query, k=5):
        q_emb = self.embedder.embed([query])[0]
        result = self.store.search(q_emb, k)
        return result["documents"][0]
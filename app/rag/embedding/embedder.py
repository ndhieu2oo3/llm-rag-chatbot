from sentence_transformers import SentenceTransformer
from app.extensions import config

class Embedder:
    def __init__(self):
        self.model = SentenceTransformer(config.EMBEDDING_MODEL)

    def embed(self, texts):
        return self.model.encode(texts, normalize_embeddings=True)
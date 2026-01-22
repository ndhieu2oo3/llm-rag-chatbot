# ===== SQLITE PATCH (MUST BE FIRST) =====
import pysqlite3
import sys
sys.modules["sqlite3"] = pysqlite3
# ======================================

import chromadb
from app.extensions import config

class ChromaStore:
    def __init__(self):
        self.client = chromadb.Client(
            settings=chromadb.Settings(
                persist_directory=config.CHROMA_DIR,
                anonymized_telemetry=False
            )
        )
        self.collection = self.client.get_or_create_collection("documents")

    def add(self, ids, embeddings, documents, metadatas):
        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas
        )

    def search(self, query_embedding, k=5):
        return self.collection.query(
            query_embeddings=[query_embedding],
            n_results=k
        )
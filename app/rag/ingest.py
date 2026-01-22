import uuid
from app.rag.chunking.text_splitter import split_text

def ingest_text(text, source, embedder, store):
    chunks = split_text(text)
    embeddings = embedder.embed(chunks)

    ids = [str(uuid.uuid4()) for _ in chunks]
    metadatas = [{"source": source}] * len(chunks)

    store.add(ids, embeddings, chunks, metadatas)
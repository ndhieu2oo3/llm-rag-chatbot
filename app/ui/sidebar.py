import streamlit as st
import os
from app.rag.ingest import ingest_text
from app.rag.loaders.pdf_loader import load_pdf
from app.rag.loaders.docx_loader import load_docx
from app.rag.loaders.txt_loader import load_txt
from app.rag.loaders.xlsx_loader import load_xlsx

LOADERS = {
    "pdf": load_pdf,
    "docx": load_docx,
    "xlsx": load_xlsx,
    "txt": load_txt,
}

def render_sidebar(embedder, store):
    st.header("📂 Upload documents")
    files = st.file_uploader(
        "Upload files",
        type=list(LOADERS.keys()),
        accept_multiple_files=True
    )

    if files:
        os.makedirs("data/raw", exist_ok=True)
        for f in files:
            path = f"data/raw/{f.name}"
            with open(path, "wb") as out:
                out.write(f.read())

            ext = f.name.split(".")[-1]
            text = LOADERS[ext](path)
            ingest_text(text, f.name, embedder, store)

            st.success(f"Ingested {f.name}")

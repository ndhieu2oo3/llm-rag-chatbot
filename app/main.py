import streamlit as st

from app.chatbot.llm_client import LLMClient
from app.chatbot.chat_engine import ChatEngine
from app.rag.embedding.embedder import Embedder
from app.rag.vectorstore.chroma_store import ChromaStore
from app.rag.retriever import Retriever
from app.ui.sidebar import render_sidebar
from app.ui.chat_panel import render_chat

st.set_page_config(layout="wide")

embedder = Embedder()
store = ChromaStore()
retriever = Retriever(embedder, store)
llm = LLMClient()
chat_engine = ChatEngine(retriever, llm)

col1, col2 = st.columns([3, 1])

with col1:
    render_chat(chat_engine)

with col2:
    render_sidebar(embedder, store)

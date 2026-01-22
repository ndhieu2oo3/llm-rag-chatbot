from app.utils import build_prompt

class ChatEngine:
    def __init__(self, retriever, llm):
        self.retriever = retriever
        self.llm = llm

    def chat(self, query):
        docs = self.retriever.retrieve(query)
        system, user = build_prompt(docs, query)
        return self.llm.chat(system, user)
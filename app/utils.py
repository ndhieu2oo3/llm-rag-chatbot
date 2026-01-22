def build_prompt(context_chunks, user_query):
    context = "\n\n".join(context_chunks)
    system_prompt = (
        "You are a helpful assistant. "
        "Answer strictly based on the provided context."
    )
    user_prompt = f"""
                    Context:
                    {context}

                    Question:
                    {user_query}
                    """
    return system_prompt, user_prompt
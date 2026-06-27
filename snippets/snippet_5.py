hyde_prompt = f"Write a short paragraph that would answer: {query}\nParagraph:"
hypothetical = chat.complete(hyde_prompt).text
query_vector = embed_model.get_text_embedding(hypothetical)
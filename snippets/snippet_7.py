response = chat.complete(
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user",
         "content": f"Context:\n{ctx}\n\nQuestion: {query}"},
    ],
    model="gpt-4o",
    extra_body={"prompt_cache_key": "rag-attention-v1"},
)
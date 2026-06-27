shield = ShieldPrompt()
result = shield.analyze(query=user_q, documents=retrieved_chunks)
if result["attackDetected"]:
    return safe_fallback(user_q)
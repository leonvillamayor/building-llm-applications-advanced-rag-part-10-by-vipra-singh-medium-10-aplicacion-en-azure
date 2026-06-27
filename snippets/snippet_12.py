# Tiered model routing
def route(query: str) -> str:
    if classifier.is_simple(query):          # GPT-4o-mini
        return "gpt-4o-mini"
    return "gpt-4o"                           # complejo
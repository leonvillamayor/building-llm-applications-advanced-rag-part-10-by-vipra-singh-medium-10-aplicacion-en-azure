from azure.ai.inference import CohereRerank
reranker = CohereRerank(
    endpoint=os.environ["COHERE_RERANK_ENDPOINT"],
    credential=cred,
)
top_docs = reranker.rerank(
    query=query,
    documents=[d.content for d in candidates],
    top_n=5,
)
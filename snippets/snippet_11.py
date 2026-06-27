from azure.identity import DefaultAzureCredential
from azure.search.documents.indexes import SearchIndexerClient

credential = DefaultAzureCredential()
indexer = SearchIndexerClient(
    endpoint="https://srch-rag-prod.search.windows.net",
    credential=credential,
)
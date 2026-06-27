from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchIndex, SearchField, VectorSearch, HnswAlgorithmConfiguration,
    VectorSearchProfile, SemanticConfiguration, SemanticField,
)

index = SearchIndex(
    name="rag-attention-paper",
    fields=[
        SearchField(name="id", type="Edm.String", key=True),
        SearchField(name="content", type="Edm.String", searchable=True),
        SearchField(name="content_vector", type="Collection(Edm.Single)",
                    searchable=True, vector_search_dimensions=3072,
                    vector_search_profile_name="hnsw-profile"),
    ],
    vector_search=VectorSearch(
        algorithms=[HnswAlgorithmConfiguration(name="hnsw")],
        profiles=[VectorSearchProfile(name="hnsw-profile",
                                      algorithm_configuration_name="hnsw")],
    ),
    semantic_configuration=SemanticConfiguration(
        name="semantic",
        prioritized_fields=SemanticField(field_name="content"),
    ),
)
SearchIndexClient(endpoint, AzureKeyCredential(key)).create_index(index)
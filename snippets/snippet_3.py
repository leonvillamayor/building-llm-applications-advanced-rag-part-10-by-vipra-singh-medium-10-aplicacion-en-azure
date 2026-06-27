from llama_index.core.node_parser import HierarchicalNodeParser, SemanticSplitterNodeParser
from llama_index.embeddings.azure import AzureOpenAIEmbedding

embed_model = AzureOpenAIEmbedding(
    model="text-embedding-3-large",
    deployment_name="text-embedding-3-large",
    api_version="2024-06-01",
)

sem_parser = SemanticSplitterNodeParser(
    buffer_size=1, breakpoint_percentile_threshold=95, embed_model=embed_model
)
hier_parser = HierarchicalNodeParser.from_defaults(chunk_sizes=[512, 256, 128])

leaf_nodes = sem_parser.get_nodes_from_documents(docs)
all_nodes = hier_parser.get_nodes_from_documents(docs) + leaf_nodes
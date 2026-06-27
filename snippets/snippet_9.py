from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry.instrumentation.requests import RequestsInstrumentor

configure_azure_monitor(connection_string=os.environ["APPINSIGHTS_CS"])
RequestsInstrumentor().instrument()

span = trace.get_current_span()
span.set_attribute("rag.retriever.top_k", 10)
span.set_attribute("rag.llm.tokens_in", response.usage.prompt_tokens)
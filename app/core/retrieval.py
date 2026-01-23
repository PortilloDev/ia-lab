from openai import OpenAI
from app.core.vectorstore import collection
from app.core.config import settings

# Usamos OpenAI para embeddings (DeepSeek no tiene embeddings)
client = OpenAI(
    api_key=settings.embeddings_api_key,
    base_url=settings.embeddings_base_url
)

def retrieve_context(query: str, k: int = 5) -> str:
    query_embedding = client.embeddings.create(
        model="text-embedding-3-small",
        input=query
    ).data[0].embedding

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k
    )

    return "\n\n".join(results["documents"][0])

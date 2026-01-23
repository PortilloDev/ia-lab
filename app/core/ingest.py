from app.core.chunking import chunk_text
from app.core.vectorstore import collection
from openai import OpenAI
from app.core.config import settings

# Usamos OpenAI para embeddings (DeepSeek no tiene embeddings)
client = OpenAI(
    api_key=settings.embeddings_api_key,
    base_url=settings.embeddings_base_url
)

def ingest_document(text: str, source: str):
    chunks = chunk_text(text)

    embeddings = client.embeddings.create(
        model="text-embedding-3-small",
        input=chunks
    )

    for i, emb in enumerate(embeddings.data):
        collection.add(
            documents=[chunks[i]],
            metadatas=[{"source": source}],
            ids=[f"{source}-{i}"],
            embeddings=[emb.embedding]
        )

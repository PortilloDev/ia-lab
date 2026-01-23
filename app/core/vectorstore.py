import chromadb

# Usar PersistentClient para que los datos se guarden en disco
client = chromadb.PersistentClient(
    path="./chroma"
)

collection = client.get_or_create_collection(
    name="knowledge-base"
)

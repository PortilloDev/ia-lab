from app.core.loaders import load_documents_from_folder
from app.core.sectioning import split_by_sections
from app.core.chunking import chunk_text
from app.core.vectorstore import collection
from openai import OpenAI
from app.core.config import settings

def ingest_folder(path: str):
    # Usamos OpenAI para embeddings (DeepSeek no tiene embeddings)
    client = OpenAI(
        api_key=settings.embeddings_api_key,
        base_url=settings.embeddings_base_url
    )
    docs = load_documents_from_folder(path)
    
    if not docs:
        print(f"⚠️  No se encontraron documentos en {path}")
        return
    
    print(f"📄 Encontrados {len(docs)} documento(s)")

    total_chunks = 0
    for doc_idx, doc in enumerate(docs, 1):
        print(f"📖 Procesando documento {doc_idx}/{len(docs)}: {doc['metadata']['source']}")
        sections = split_by_sections(doc["content"])
        print(f"   📑 {len(sections)} sección(es) encontrada(s)")

        for idx, section in enumerate(sections):
            chunks = chunk_text(section)
            print(f"   ✂️  Sección {idx+1}: {len(chunks)} chunk(s)")

            embeddings = client.embeddings.create(
                model="text-embedding-3-small",
                input=chunks
            )

            for i, emb in enumerate(embeddings.data):
                collection.add(
                    documents=[chunks[i]],
                    embeddings=[emb.embedding],
                    metadatas=[{
                        **doc["metadata"],
                        "section": idx
                    }],
                    ids=[f"{doc['metadata']['source']}-{idx}-{i}"]
                )
                total_chunks += 1
    
    print(f"✅ Total de chunks indexados: {total_chunks}")

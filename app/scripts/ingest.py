from app.core.ingest_folder import ingest_folder
from app.core.vectorstore import collection
from pathlib import Path

if __name__ == "__main__":
    print("🔍 Iniciando ingestión de documentos...")
    print(f"📦 Documentos en colección antes: {collection.count()}")
    
    # La ruta debe ser relativa al directorio raíz del proyecto
    # donde se ejecuta el script
    documents_path = Path(__file__).parent.parent / "documents"
    
    if not documents_path.exists():
        print(f"❌ No se encuentra la carpeta de documentos: {documents_path}")
        print(f"   Directorio actual: {Path.cwd()}")
        raise FileNotFoundError(f"No se encuentra: {documents_path}")
    
    print(f"📁 Carpeta de documentos: {documents_path}")
    
    try:
        ingest_folder(str(documents_path))
        print(f"📦 Documentos en colección después: {collection.count()}")
        print("✅ Documentos indexados correctamente")
    except Exception as e:
        print(f"❌ Error durante la ingestión: {e}")
        import traceback
        traceback.print_exc()
        raise

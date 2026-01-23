from pathlib import Path
from docx import Document

def load_docx(path: Path) -> str:
    doc = Document(path)
    return "\n".join(p.text for p in doc.paragraphs if p.text.strip())

def load_documents_from_folder(base_path: str) -> list[dict]:
    documents = []

    base = Path(base_path)

    for file in base.rglob("*.docx"):
        domain = file.parent.name

        content = load_docx(file)

        documents.append({
            "content": content,
            "metadata": {
                "source": file.name,
                "domain": domain,
                "path": str(file)
            }
        })

    return documents

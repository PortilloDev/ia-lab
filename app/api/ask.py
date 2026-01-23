from fastapi import APIRouter
from app.core.retrieval import retrieve_context
from app.core.llm import get_llm_client


router = APIRouter()
client = get_llm_client()

@router.post("/ask")
async def ask(question: str):
    context = retrieve_context(question)

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "Responde usando el contexto"},
            {"role": "user", "content": build_prompt(question, context)}
        ]
    )

    return {"answer": response.choices[0].message.content}



def build_prompt(question: str, context: str) -> str:
    return f"""
Eres un asistente experto.
Responde SOLO usando el contexto.

Contexto:
{context}

Pregunta:
{question}

Si no encuentras la respuesta en el contexto, di claramente que no aparece.
"""
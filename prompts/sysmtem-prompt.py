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

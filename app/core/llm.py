from openai import OpenAI
from app.core.config import settings

def get_llm_client():
    return OpenAI(
        api_key=settings.llm_api_key,
        base_url=settings.llm_base_url
    )

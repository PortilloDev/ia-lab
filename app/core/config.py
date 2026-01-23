from pydantic import BaseModel, field_validator
import os
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseModel):
    llm_api_key: str = os.environ["LLM_API_KEY"]
    llm_base_url: str = os.environ["LLM_BASE_URL"]
    # Para embeddings, usamos OpenAI por defecto (DeepSeek no tiene embeddings)
    # Intenta usar EMBEDDINGS_API_KEY, si no existe usa OPENAI_API_KEY
    embeddings_api_key: str = os.environ.get("EMBEDDINGS_API_KEY") or os.environ.get("OPENAI_API_KEY", "")
    embeddings_base_url: str = os.environ.get("EMBEDDINGS_BASE_URL", "https://api.openai.com/v1")
    
    @field_validator('embeddings_api_key')
    @classmethod
    def validate_embeddings_api_key(cls, v):
        if not v or v.strip() == "":
            raise ValueError(
                "Se requiere EMBEDDINGS_API_KEY o OPENAI_API_KEY para embeddings. "
                "DeepSeek no tiene embeddings, necesitas una API key de OpenAI. "
                "Configura una de estas variables en tu archivo .env"
            )
        return v

settings = Settings()

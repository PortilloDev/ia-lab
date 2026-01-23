from pydantic import BaseModel
import os
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseModel):
    llm_api_key: str = os.environ["DEEPSEEK_API_KEY"]

settings = Settings()

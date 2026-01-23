from fastapi import FastAPI
from langgraph.graph import StateGraph
from app.api.ask import router as ask_router


app = FastAPI(title="AI Engineering Lab")

app.include_router(ask_router)

@app.get("/health")
async def health():
    return {"status": "ok"}
from fastapi import FastAPI
from langgraph.graph import StateGraph


app = FastAPI(title="AI Engineering Lab")

@app.get("/health")
async def health():
    return {"status": "ok"}
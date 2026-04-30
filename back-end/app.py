from fastapi import FastAPI
from pydantic import BaseModel
from agent import StudyAgent

app = FastAPI(title="DocPilot")
agent = StudyAgent()


class IngestRequest(BaseModel):
    source: str
    text: str


class AskRequest(BaseModel):
    question: str


@app.get("/")
def root():
    return {"status": "ok", "app": "DocPilot"}


@app.post("/ingest")
def ingest(req: IngestRequest):
    agent.rag.add_document(source=req.source, text=req.text)
    return {"status": "ingested", "source": req.source}


@app.post("/ask")
def ask(req: AskRequest):
    response = agent.ask(req.question)
    return response.model_dump()
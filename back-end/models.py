from pydantic import BaseModel
from typing import List, Optional, Literal, Dict, Any


class DocumentChunk(BaseModel):
    chunk_id: str
    source: str
    text: str


class RetrievedChunk(BaseModel):
    chunk_id: str
    source: str
    text: str
    score: float


class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant", "tool"]
    content: str
    name: Optional[str] = None


class MemoryItem(BaseModel):
    key: str
    value: str


class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    answer: str
    used_chunks: List[RetrievedChunk]
    used_memories: List[MemoryItem]
    tool_trace: List[Dict[str, Any]]
import os
import json
import uuid
from typing import List
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from models import DocumentChunk, RetrievedChunk


class SimpleRAG:
    def __init__(self, store_path: str = "data/vector_store.json"):
        self.store_path = store_path
        os.makedirs(os.path.dirname(self.store_path), exist_ok=True)
        self.chunks: List[DocumentChunk] = []
        self.vectorizer = TfidfVectorizer()
        self.matrix = None

        if os.path.exists(self.store_path):
            self._load()

    def _load(self):
        with open(self.store_path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        self.chunks = [DocumentChunk(**item) for item in raw]
        self._rebuild_index()

    def _save(self):
        with open(self.store_path, "w", encoding="utf-8") as f:
            json.dump([c.model_dump() for c in self.chunks], f, ensure_ascii=False, indent=2)

    def _rebuild_index(self):
        texts = [c.text for c in self.chunks]
        if texts:
            self.matrix = self.vectorizer.fit_transform(texts)
        else:
            self.matrix = None

    def add_document(self, source: str, text: str, chunk_size: int = 500):
        chunks = self._chunk_text(text, chunk_size=chunk_size)
        for chunk_text in chunks:
            self.chunks.append(
                DocumentChunk(
                    chunk_id=str(uuid.uuid4()),
                    source=source,
                    text=chunk_text
                )
            )
        self._save()
        self._rebuild_index()

    def _chunk_text(self, text: str, chunk_size: int = 500) -> List[str]:
        text = text.strip()
        if not text:
            return []

        parts = []
        start = 0
        while start < len(text):
            end = min(len(text), start + chunk_size)
            parts.append(text[start:end])
            start = end
        return parts

    def search(self, query: str, top_k: int = 3) -> List[RetrievedChunk]:
        if not self.chunks or self.matrix is None:
            return []

        query_vec = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vec, self.matrix)[0]
        ranked = sorted(enumerate(scores), key=lambda x: x[1], reverse=True)[:top_k]

        results = []
        for idx, score in ranked:
            c = self.chunks[idx]
            results.append(
                RetrievedChunk(
                    chunk_id=c.chunk_id,
                    source=c.source,
                    text=c.text,
                    score=float(score)
                )
            )
        return results
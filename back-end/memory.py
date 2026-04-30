import json
import os
from typing import List, Optional
from models import MemoryItem


class MemoryStore:
    def __init__(self, path: str = "data/memory.json"):
        self.path = path
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        if not os.path.exists(self.path):
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump({}, f)

    def _load(self) -> dict:
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save(self, data: dict) -> None:
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def save_memory(self, key: str, value: str) -> MemoryItem:
        data = self._load()
        data[key] = value
        self._save(data)
        return MemoryItem(key=key, value=value)

    def get_memory(self, key: str) -> Optional[MemoryItem]:
        data = self._load()
        if key not in data:
            return None
        return MemoryItem(key=key, value=data[key])

    def list_memories(self) -> List[MemoryItem]:
        data = self._load()
        return [MemoryItem(key=k, value=v) for k, v in data.items()]
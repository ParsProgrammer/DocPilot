import json
from typing import List, Dict, Any
from models import AskResponse, RetrievedChunk, MemoryItem
from llm import call_model, SYSTEM_PROMPT
from rag import SimpleRAG
from memory import MemoryStore


class StudyAgent:
    def __init__(self):
        self.rag = SimpleRAG()
        self.memory = MemoryStore()

    def ask(self, question: str) -> AskResponse:
        tool_trace: List[Dict[str, Any]] = []
        used_chunks: List[RetrievedChunk] = []
        used_memories: List[MemoryItem] = []

        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ]

        for _ in range(5):
            response = call_model(messages)
            msg = response.choices[0].message

            if msg.tool_calls:
                messages.append({
                    "role": "assistant",
                    "content": msg.content or "",
                    "tool_calls": [
                        {
                            "id": tc.id,
                            "type": tc.type,
                            "function": {
                                "name": tc.function.name,
                                "arguments": tc.function.arguments
                            }
                        }
                        for tc in msg.tool_calls
                    ]
                })

                for tc in msg.tool_calls:
                    tool_name = tc.function.name
                    args = json.loads(tc.function.arguments or "{}")

                    result = self._run_tool(tool_name, args, used_chunks, used_memories)
                    tool_trace.append({
                        "tool": tool_name,
                        "args": args,
                        "result": result
                    })

                    messages.append({
                        "role": "tool",
                        "tool_call_id": tc.id,
                        "name": tool_name,
                        "content": json.dumps(result, ensure_ascii=False)
                    })
            else:
                return AskResponse(
                    answer=msg.content or "",
                    used_chunks=used_chunks,
                    used_memories=used_memories,
                    tool_trace=tool_trace
                )

        return AskResponse(
            answer="I could not complete the request within the tool loop limit.",
            used_chunks=used_chunks,
            used_memories=used_memories,
            tool_trace=tool_trace
        )

    def _run_tool(
        self,
        tool_name: str,
        args: dict,
        used_chunks: List[RetrievedChunk],
        used_memories: List[MemoryItem]
    ):
        if tool_name == "search_docs":
            results = self.rag.search(args["query"], top_k=3)
            used_chunks.extend(results)
            return [r.model_dump() for r in results]

        if tool_name == "save_memory":
            item = self.memory.save_memory(args["key"], args["value"])
            used_memories.append(item)
            return item.model_dump()

        if tool_name == "get_memory":
            item = self.memory.get_memory(args["key"])
            if item:
                used_memories.append(item)
                return item.model_dump()
            return {"error": "not found"}

        if tool_name == "list_memories":
            items = self.memory.list_memories()
            used_memories.extend(items)
            return [i.model_dump() for i in items]

        return {"error": f"Unknown tool: {tool_name}"}
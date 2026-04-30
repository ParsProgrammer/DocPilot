# 🚀 DocPilot — AI Study Assistant (RAG + Agents + Memory)

DocPilot is a backend system that demonstrates how to build **production-style LLM applications** using:

* Retrieval-Augmented Generation (RAG)
* Function Calling / Tool Use
* ReAct-style Agent Workflows
* Persistent Memory
* FastAPI backend

The goal of this project is to move beyond simple chatbot demos and showcase how to design **structured, reliable, and extensible AI systems**.

---

# 🧠 What This Project Does

DocPilot allows you to:

1. Upload study notes or documents
2. Ask questions grounded in your data
3. Automatically retrieve relevant information (RAG)
4. Use tools (function calling) instead of hallucinating
5. Store and recall long-term memory (user preferences, facts)

---

# 🏗️ System Architecture

```text
User → FastAPI → Agent (ReAct loop)
                     ↓
              Tool Calls (Function Calling)
                     ↓
     ┌───────────────┬───────────────┐
     │               │               │
  RAG System     Memory Store     Other Tools
```

### Core Components

* **FastAPI** → API layer (`/ask`, `/ingest`)
* **Agent (ReAct loop)** → decides when to use tools
* **RAG system** → retrieves relevant document chunks
* **Memory store** → persists user data across sessions
* **LLM (OpenAI API)** → reasoning + response generation

---

# 🔑 Key Concepts Implemented

## 1. Retrieval-Augmented Generation (RAG)

* Documents are chunked and stored
* Relevant chunks are retrieved per query
* Only relevant context is passed to the model

## 2. Context Management

* Limits prompt size
* Selects only useful chunks and memory
* Avoids noisy or excessive input

## 3. Function Calling

* The model does NOT directly access data
* It requests tools (e.g., `search_docs`)
* The backend executes tools safely

## 4. ReAct Pattern

* The agent iteratively:

  * reasons
  * calls tools
  * observes results
  * continues

## 5. Memory System

* Stores durable user preferences and facts
* Retrieved and injected into future prompts

---

# 📂 Project Structure

```text
docpilot/
├── app.py              # FastAPI entrypoint
├── agent.py            # ReAct agent loop
├── llm.py              # OpenAI client + tool definitions
├── rag.py              # Retrieval system
├── memory.py           # Persistent memory
├── models.py           # Data models
├── requirements.txt
├── .env
└── data/
    ├── vector_store.json
    └── memory.json
```

---

# ⚙️ Requirements

* Python 3.9+
* OpenAI API key

### Python dependencies

Installed via:

```bash
pip install -r requirements.txt
```

Main libraries:

* fastapi
* uvicorn
* openai
* scikit-learn
* numpy
* python-dotenv

---

# 🔐 Environment Setup

Create a `.env` file:

```text
OPENAI_API_KEY=your_api_key_here
```

---

# ▶️ How to Run

### 1. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Start the server

```bash
python -m uvicorn app:app --reload
```

### 4. Open API docs

```text
http://127.0.0.1:8000/docs
```

---

# 🧪 Example API Usage

## 1. Ingest a document

```json
POST /ingest
{
  "source": "rag_notes.txt",
  "text": "RAG retrieves relevant chunks before generation."
}
```

---

## 2. Ask a question

```json
POST /ask
{
  "question": "What is RAG according to my notes?"
}
```

---

## 3. Save memory

```json
POST /ask
{
  "question": "Remember that I prefer concise explanations."
}
```

---

## 4. Recall memory

```json
POST /ask
{
  "question": "What do you remember about me?"
}
```

---

# 📊 Example Response

```json
{
  "answer": "...",
  "used_chunks": [...],
  "used_memories": [...],
  "tool_trace": [...]
}
```

### Important fields:

* **used_chunks** → proves RAG worked
* **used_memories** → shows memory usage
* **tool_trace** → shows function calls (ReAct behavior)

---

# 🎯 Design Principles

* **LLM is not the source of truth**
* Use deterministic systems for data + calculations
* Keep AI as a reasoning layer on top
* Always validate and structure outputs
* Prefer tool usage over hallucination

---

# ⚠️ Known Limitations (v1)

* Uses TF-IDF instead of embeddings
* No authentication or multi-user support
* Basic memory strategy (key-value)
* No frontend UI
* Minimal error handling

---

# 🚀 Future Improvements

* Replace TF-IDF with vector embeddings
* Add source citations in answers
* Improve context window management
* Introduce memory types (short-term vs long-term)
* Add conversation history
* Build React frontend
* Add evaluation & testing framework
* Migrate to MCP-style architecture

---

# 🧠 Why This Project Matters

This project demonstrates how to build **real-world AI systems**, not just chatbots.

It reflects patterns used in:

* AI copilots
* enterprise knowledge systems
* agent-based workflows
* AI SaaS platforms

---

# 🧑‍💻 Author

Mobin Shahidi
AI Engineer | Full-stack Systems

---

# ⭐ If you found this useful

Consider starring the repo and using it as a base for your own AI systems 🚀

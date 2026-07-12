# 🧠 Agent Memory Harness — AI Agent Memory Management System

> A production-grade memory harness for AI/LLM agents — managing **episodic**, **semantic**, and **working memory** with RAG retrieval, all orchestrated via **Temporal workflows**.

[![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)](https://python.org)
[![React](https://img.shields.io/badge/React-18-61DAFB?logo=react)](https://reactjs.org)
[![Temporal](https://img.shields.io/badge/Temporal-Workflow-purple)](https://temporal.io)
[![Qdrant](https://img.shields.io/badge/Vector_DB-Qdrant-green)](https://qdrant.tech)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

---

## 🎯 Project Vision

AI agents are only as good as their memory. This harness provides a **unified memory layer** for LLM-based agents:

- 📝 **Episodic Memory** — What happened in past conversations/sessions
- 🧠 **Semantic Memory** — Facts, knowledge, and learned information  
- ⚡ **Working Memory** — Current context window management
- 🔍 **RAG Retrieval** — Fast vector similarity search for relevant memories
- 🔄 **Memory Consolidation** — Background summarization and importance scoring

This is a critical piece of infrastructure for any serious AI agent system, and demonstrates deep understanding of LLM architecture — making it a **killer portfolio project** for AI/ML remote roles.

---

## 🏗️ Architecture Overview

```
┌──────────────────────────────────────────────────────────────────┐
│                     React Dashboard (UI)                         │
│  Memory Explorer | Session Viewer | Analytics | Config           │
└─────────────────────────┬────────────────────────────────────────┘
                          │ REST / WebSocket
┌─────────────────────────▼────────────────────────────────────────┐
│                     FastAPI Backend (Python)                      │
│  Memory API | Retrieval API | Session API | Agent API            │
└──────┬──────────────────┬──────────────────┬──────────────────────┘
       │                  │                  │
       ▼                  ▼                  ▼
┌─────────────┐  ┌────────────────┐  ┌──────────────────────────────┐
│  Qdrant      │  │  PostgreSQL    │  │  Temporal Workflow Engine     │
│  (Vectors)   │  │  (Metadata)    │  │                              │
│              │  │                │  │  MemoryConsolidationWorkflow  │
│  • Episodes  │  │  • Sessions    │  │  ├── ChunkEpisodesActivity    │
│  • Semantics │  │  • Agents      │  │  ├── EmbedMemoriesActivity    │
│  • Context   │  │  • Memory logs │  │  ├── ScoreImportanceActivity  │
└─────────────┘  └────────────────┘  │  ├── UpsertToVectorDBActivity │
                                      │  └── PruneOldMemoriesActivity │
                                      │                              │
                                      │  RAGRetrievalWorkflow         │
                                      │  ├── QueryEmbeddingActivity   │
                                      │  ├── VectorSearchActivity     │
                                      │  └── RerankActivity           │
                                      └──────────────────────────────┘
```

---

## 📁 Project Structure

```
agent-memory-harness/
├── backend/                              # Python FastAPI backend
│   ├── app/
│   │   ├── main.py                       # FastAPI app entry point
│   │   ├── api/
│   │   │   ├── memory.py                 # Memory CRUD endpoints
│   │   │   ├── retrieval.py              # RAG retrieval endpoints
│   │   │   ├── sessions.py               # Agent session endpoints
│   │   │   └── agents.py                 # Agent management
│   │   ├── core/
│   │   │   ├── config.py                 # Settings & env vars
│   │   │   └── embeddings.py             # Embedding model abstraction
│   │   ├── models/
│   │   │   ├── memory.py                 # Memory data models
│   │   │   └── session.py                # Session data models
│   │   └── services/
│   │       ├── vector_store.py           # Qdrant client abstraction
│   │       ├── llm_service.py            # LLM for summarization
│   │       └── importance_scorer.py      # Memory importance scoring
│   ├── temporal/
│   │   ├── workflows/
│   │   │   ├── memory_consolidation.py   # Memory consolidation workflow
│   │   │   └── rag_retrieval.py          # RAG retrieval workflow
│   │   ├── activities/
│   │   │   ├── chunk_episodes.py         # Split episodes into chunks
│   │   │   ├── embed_memories.py         # Generate embeddings
│   │   │   ├── score_importance.py       # LLM importance scoring
│   │   │   ├── upsert_vector_db.py       # Store in Qdrant
│   │   │   ├── prune_memories.py         # Remove low-value memories
│   │   │   ├── query_embedding.py        # Embed retrieval query
│   │   │   ├── vector_search.py          # Qdrant similarity search
│   │   │   └── rerank.py                 # Cross-encoder reranking
│   │   └── worker.py
│   ├── tests/
│   ├── pyproject.toml
│   └── Dockerfile
├── frontend/                             # React + TypeScript frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── MemoryExplorer/           # Browse & search memories
│   │   │   ├── SessionViewer/            # View agent sessions
│   │   │   ├── MemoryGraph/              # D3 memory graph viz
│   │   │   └── Analytics/               # Memory stats & charts
│   │   ├── pages/
│   │   ├── hooks/
│   │   └── store/
│   ├── package.json
│   └── vite.config.ts
├── docker-compose.yml
├── docs/
│   ├── ARCHITECTURE.md
│   ├── MEMORY_TYPES.md                   # Deep dive on memory taxonomy
│   └── RETRIEVAL_STRATEGIES.md
└── README.md
```

---

## 🧠 Memory Types

### Episodic Memory
Specific events, conversations, and interactions. Stored with timestamps and associated agent/user IDs. Automatically chunked and embedded via the consolidation workflow.

### Semantic Memory
Distilled facts and knowledge extracted from episodes. The LLM summarizes recurring patterns into stable knowledge entries. These have higher retrieval weight.

### Working Memory
The active context window. Manages what fits in the current LLM context by combining:
- Recent episodic memories (last N turns)
- Retrieved semantic memories (top-K by relevance)
- Retrieved episodic memories (top-K by recency + relevance)

---

## 🚀 Milestones & Roadmap

### ✅ Phase 1 — Foundation (Weeks 1–2)
- [ ] Qdrant + PostgreSQL setup via Docker
- [ ] Basic memory CRUD API
- [ ] Text embedding integration (OpenAI / sentence-transformers)
- [ ] Simple vector search retrieval

### 🔨 Phase 2 — Temporal Workflows (Weeks 3–4)
- [ ] `MemoryConsolidationWorkflow` — chunk, embed, score, store, prune
- [ ] `RAGRetrievalWorkflow` — embed query, search, rerank
- [ ] Scheduled consolidation (cron-based Temporal schedules)
- [ ] React memory explorer dashboard

### 🚀 Phase 3 — Intelligence (Weeks 5–8)
- [ ] LLM-based importance scoring (1–10 scale)
- [ ] Automatic semantic memory extraction from episodes
- [ ] Memory decay (exponential decay based on age + access frequency)
- [ ] Cross-encoder reranking (Cohere / local model)
- [ ] Memory graph visualization (D3.js)

### 🌟 Phase 4 — Production (Weeks 9–12)
- [ ] Multi-agent memory isolation & sharing
- [ ] Memory versioning and rollback
- [ ] Privacy controls (PII detection and redaction)
- [ ] Python SDK for easy agent integration
- [ ] OpenTelemetry observability

---

## 🛠️ Tech Stack

| Layer | Technology | Why |
|-------|-----------|-----|
| Backend API | FastAPI (Python 3.11+) | Async, perfect for I/O-heavy AI workloads |
| Workflow Engine | Temporal | Durable consolidation pipelines, scheduled jobs |
| Vector DB | Qdrant | Fast ANN search, rich filtering, cloud-ready |
| Relational DB | PostgreSQL | Session metadata, agent registry |
| Embeddings | OpenAI text-embedding-3 / sentence-transformers | Flexible embedding backend |
| LLM | OpenAI GPT-4o / Gemini 1.5 Pro | Summarization & importance scoring |
| Frontend | React 18 + TypeScript + Vite | Modern dashboard |
| Visualization | D3.js + Recharts | Memory graph & analytics |
| CI/CD | GitHub Actions | Automated testing and deployment |
| Containers | Docker + Docker Compose | Reproducible dev environment |

---

## ⚡ Quick Start

### Prerequisites
- Python 3.11+, Node.js 20+, Docker + Docker Compose

```bash
git clone https://github.com/OnHighEngineer/agent-memory-harness.git
cd agent-memory-harness

# Start all infrastructure (Temporal, Qdrant, PostgreSQL)
docker-compose up -d

# Backend
cd backend && uv sync
uv run uvicorn app.main:app --reload --port 8001
# In another terminal: Temporal worker
uv run python temporal/worker.py

# Frontend
cd frontend && npm install && npm run dev
```

---

## 🔗 Related Projects

- [code-pr-reviewer](https://github.com/OnHighEngineer/code-pr-reviewer) — AI-powered PR review agent (uses this memory harness)
- [llm-inference-engine](https://github.com/OnHighEngineer/llm-inference-engine) — LLM inference serving engine

---

## 📜 License

MIT — see [LICENSE](LICENSE)

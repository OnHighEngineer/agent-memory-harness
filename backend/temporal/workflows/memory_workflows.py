import asyncio
import dataclasses
from datetime import timedelta
from typing import Optional

from temporalio import workflow, activity
from temporalio.client import Client
from temporalio.worker import Worker


# ──────────────────────────────────────────────────────────────────────────────
# Data Classes
# ──────────────────────────────────────────────────────────────────────────────

@dataclasses.dataclass
class EpisodeChunk:
    """A single chunk of an episode, ready for embedding."""
    chunk_id: str
    agent_id: str
    session_id: str
    text: str
    timestamp: str
    metadata: dict


@dataclasses.dataclass
class EmbeddedChunk:
    """A chunk with its vector embedding."""
    chunk: EpisodeChunk
    embedding: list[float]
    importance_score: float   # 0.0 – 1.0


@dataclasses.dataclass
class MemoryConsolidationRequest:
    """Input to the MemoryConsolidationWorkflow."""
    agent_id: str
    session_id: str
    raw_episodes: list[str]   # Raw conversation turns or events
    consolidation_config: dict


@dataclasses.dataclass
class MemoryConsolidationResult:
    """Output of the MemoryConsolidationWorkflow."""
    agent_id: str
    chunks_stored: int
    chunks_pruned: int
    semantic_memories_extracted: int
    workflow_run_id: str


# ──────────────────────────────────────────────────────────────────────────────
# RAG Retrieval Data Classes
# ──────────────────────────────────────────────────────────────────────────────

@dataclasses.dataclass
class RAGRetrievalRequest:
    """Input to the RAGRetrievalWorkflow."""
    agent_id: str
    query: str
    top_k: int = 10
    rerank: bool = True
    memory_types: list[str] = dataclasses.field(
        default_factory=lambda: ["episodic", "semantic"]
    )


@dataclasses.dataclass
class RetrievedMemory:
    """A single retrieved memory with relevance score."""
    memory_id: str
    text: str
    memory_type: str   # "episodic" | "semantic" | "working"
    relevance_score: float
    timestamp: str
    metadata: dict


@dataclasses.dataclass
class RAGRetrievalResult:
    """Output of the RAGRetrievalWorkflow."""
    query: str
    memories: list[RetrievedMemory]
    context_window: str   # Formatted string ready to inject into LLM prompt
    total_tokens_estimated: int


# ──────────────────────────────────────────────────────────────────────────────
# Activities — Memory Consolidation
# ──────────────────────────────────────────────────────────────────────────────

@activity.defn
async def chunk_episodes(request: MemoryConsolidationRequest) -> list[EpisodeChunk]:
    """
    Split raw episode text into semantically coherent chunks.
    Uses a sliding window with overlap to preserve context boundaries.
    """
    activity.logger.info(
        f"Chunking {len(request.raw_episodes)} episodes for agent {request.agent_id}"
    )
    # TODO: Implement semantic chunking (e.g., with langchain TextSplitter or custom)
    # TODO: Preserve speaker turns and timestamps

    # ── STUB ──
    chunks = []
    for i, episode in enumerate(request.raw_episodes):
        chunk = EpisodeChunk(
            chunk_id=f"{request.session_id}-{i}",
            agent_id=request.agent_id,
            session_id=request.session_id,
            text=episode,
            timestamp="2026-07-12T09:00:00Z",
            metadata={"chunk_index": i},
        )
        chunks.append(chunk)
    return chunks


@activity.defn
async def embed_memories(chunks: list[EpisodeChunk]) -> list[EmbeddedChunk]:
    """
    Generate vector embeddings for each memory chunk.
    Supports OpenAI text-embedding-3-small/large and local sentence-transformers.
    """
    activity.logger.info(f"Embedding {len(chunks)} memory chunks")
    # TODO: Call embedding API (OpenAI / HuggingFace)
    # TODO: Batch calls to stay within rate limits

    # ── STUB ──
    return [
        EmbeddedChunk(
            chunk=chunk,
            embedding=[0.1] * 1536,   # OpenAI embedding dim
            importance_score=0.5,
        )
        for chunk in chunks
    ]


@activity.defn
async def score_importance(embedded: list[EmbeddedChunk]) -> list[EmbeddedChunk]:
    """
    Use an LLM to score each memory's importance on a 0–1 scale.
    High-importance memories are retained longer before pruning.
    """
    activity.logger.info(f"Scoring importance for {len(embedded)} memories")
    # TODO: Build importance scoring prompt
    # TODO: Call LLM, parse JSON response with scores
    # TODO: Apply heuristics (recency boost, user-flagged memories)

    # ── STUB: Random scores for now ──
    import random
    for em in embedded:
        em.importance_score = random.uniform(0.3, 0.95)
    return embedded


@activity.defn
async def upsert_to_vector_db(embedded: list[EmbeddedChunk]) -> int:
    """
    Upsert embedded memory chunks into Qdrant vector database.
    Returns the number of chunks successfully stored.
    """
    activity.logger.info(f"Upserting {len(embedded)} chunks to Qdrant")
    # TODO: Connect to Qdrant
    # TODO: Batch upsert with payload (metadata, text, agent_id, timestamp)
    # from qdrant_client import QdrantClient
    # client = QdrantClient("localhost", port=6333)
    # client.upsert(collection_name="memories", points=[...])

    return len(embedded)


@activity.defn
async def prune_old_memories(agent_id: str, config: dict) -> int:
    """
    Remove low-importance, old memories to keep the vector DB lean.
    Uses a combination of: age decay, importance score, and access frequency.
    Returns the number of memories pruned.
    """
    activity.logger.info(f"Pruning old memories for agent {agent_id}")
    # TODO: Query Qdrant for memories older than threshold with low importance
    # TODO: Delete pruned memories and log to PostgreSQL

    # ── STUB ──
    return 0


# ──────────────────────────────────────────────────────────────────────────────
# Activities — RAG Retrieval
# ──────────────────────────────────────────────────────────────────────────────

@activity.defn
async def embed_query(query: str) -> list[float]:
    """Embed the retrieval query using the same model as stored memories."""
    activity.logger.info(f"Embedding retrieval query: {query[:80]}...")
    # TODO: Call embedding API
    return [0.1] * 1536   # STUB


@activity.defn
async def vector_search(
    agent_id: str,
    query_embedding: list[float],
    top_k: int,
    memory_types: list[str],
) -> list[RetrievedMemory]:
    """
    Perform ANN similarity search in Qdrant, filtered by agent_id and memory_type.
    """
    activity.logger.info(f"Vector searching top {top_k} for agent {agent_id}")
    # TODO: Qdrant filtered search
    # results = client.search(
    #     collection_name="memories",
    #     query_vector=query_embedding,
    #     query_filter=Filter(must=[FieldCondition(key="agent_id", match=MatchValue(value=agent_id))]),
    #     limit=top_k,
    # )

    # ── STUB ──
    return [
        RetrievedMemory(
            memory_id=f"mem-{i}",
            text=f"Sample memory {i}",
            memory_type="episodic",
            relevance_score=0.9 - i * 0.1,
            timestamp="2026-07-10T12:00:00Z",
            metadata={},
        )
        for i in range(min(top_k, 3))
    ]


@activity.defn
async def rerank_memories(
    query: str, memories: list[RetrievedMemory]
) -> list[RetrievedMemory]:
    """
    Re-rank retrieved memories using a cross-encoder for better relevance.
    Uses Cohere rerank API or a local cross-encoder model.
    """
    activity.logger.info(f"Reranking {len(memories)} retrieved memories")
    # TODO: Call Cohere rerank API or local cross-encoder
    # Sorted by relevance_score descending (stub: already sorted)
    return sorted(memories, key=lambda m: m.relevance_score, reverse=True)


# ──────────────────────────────────────────────────────────────────────────────
# Workflows
# ──────────────────────────────────────────────────────────────────────────────

@workflow.defn
class MemoryConsolidationWorkflow:
    """
    Temporal workflow that consolidates raw agent episodes into the memory store.

    This runs after each agent session ends (or on a cron schedule):
      1. Chunk raw episodes into semantic units
      2. Generate embeddings for each chunk
      3. Score importance with LLM
      4. Upsert to Qdrant vector DB
      5. Prune low-value old memories

    Durable by design: if the server restarts mid-consolidation, Temporal
    picks up exactly where it left off — no lost work.
    """

    @workflow.run
    async def run(self, request: MemoryConsolidationRequest) -> MemoryConsolidationResult:
        workflow.logger.info(
            f"MemoryConsolidationWorkflow started for agent={request.agent_id}, "
            f"session={request.session_id}"
        )

        # ── Step 1: Chunk episodes ─────────────────────────────────────────
        chunks: list[EpisodeChunk] = await workflow.execute_activity(
            chunk_episodes,
            request,
            start_to_close_timeout=timedelta(minutes=2),
            retry_policy=workflow.RetryPolicy(maximum_attempts=3),
        )
        workflow.logger.info(f"Chunked into {len(chunks)} pieces")

        # ── Step 2: Embed chunks ───────────────────────────────────────────
        embedded: list[EmbeddedChunk] = await workflow.execute_activity(
            embed_memories,
            chunks,
            start_to_close_timeout=timedelta(minutes=5),
            retry_policy=workflow.RetryPolicy(
                maximum_attempts=3,
                initial_interval=timedelta(seconds=10),
                backoff_coefficient=2.0,
            ),
        )

        # ── Step 3: Score importance ───────────────────────────────────────
        scored: list[EmbeddedChunk] = await workflow.execute_activity(
            score_importance,
            embedded,
            start_to_close_timeout=timedelta(minutes=5),
            retry_policy=workflow.RetryPolicy(maximum_attempts=2),
        )

        # ── Step 4: Upsert to Qdrant ───────────────────────────────────────
        stored_count: int = await workflow.execute_activity(
            upsert_to_vector_db,
            scored,
            start_to_close_timeout=timedelta(minutes=3),
            retry_policy=workflow.RetryPolicy(maximum_attempts=3),
        )

        # ── Step 5: Prune old memories ─────────────────────────────────────
        pruned_count: int = await workflow.execute_activity(
            prune_old_memories,
            args=[request.agent_id, request.consolidation_config],
            start_to_close_timeout=timedelta(minutes=2),
        )

        return MemoryConsolidationResult(
            agent_id=request.agent_id,
            chunks_stored=stored_count,
            chunks_pruned=pruned_count,
            semantic_memories_extracted=0,   # TODO: Phase 3
            workflow_run_id=workflow.info().run_id,
        )


@workflow.defn
class RAGRetrievalWorkflow:
    """
    Temporal workflow for retrieving relevant memories for an agent query.

    Steps:
      1. Embed the query
      2. Vector similarity search in Qdrant
      3. Optional: Cross-encoder reranking
      4. Format context window for LLM injection
    """

    @workflow.run
    async def run(self, request: RAGRetrievalRequest) -> RAGRetrievalResult:
        workflow.logger.info(
            f"RAGRetrievalWorkflow: query='{request.query[:60]}...' "
            f"agent={request.agent_id}"
        )

        # ── Step 1: Embed query ────────────────────────────────────────────
        query_embedding: list[float] = await workflow.execute_activity(
            embed_query,
            request.query,
            start_to_close_timeout=timedelta(seconds=30),
            retry_policy=workflow.RetryPolicy(maximum_attempts=3),
        )

        # ── Step 2: Vector search ──────────────────────────────────────────
        memories: list[RetrievedMemory] = await workflow.execute_activity(
            vector_search,
            args=[request.agent_id, query_embedding, request.top_k, request.memory_types],
            start_to_close_timeout=timedelta(seconds=30),
            retry_policy=workflow.RetryPolicy(maximum_attempts=3),
        )

        # ── Step 3: Rerank (optional) ──────────────────────────────────────
        if request.rerank and len(memories) > 1:
            memories = await workflow.execute_activity(
                rerank_memories,
                args=[request.query, memories],
                start_to_close_timeout=timedelta(seconds=30),
            )

        # ── Step 4: Format context window ─────────────────────────────────
        context_lines = [
            f"[{m.memory_type.upper()} - {m.timestamp[:10]}] {m.text}"
            for m in memories
        ]
        context_window = "\n".join(context_lines)
        estimated_tokens = len(context_window.split()) * 1.3

        return RAGRetrievalResult(
            query=request.query,
            memories=memories,
            context_window=context_window,
            total_tokens_estimated=int(estimated_tokens),
        )


# ──────────────────────────────────────────────────────────────────────────────
# Worker Entry Point
# ──────────────────────────────────────────────────────────────────────────────

TASK_QUEUE = "memory-harness-queue"


async def run_worker():
    client = await Client.connect("localhost:7233")
    worker = Worker(
        client,
        task_queue=TASK_QUEUE,
        workflows=[MemoryConsolidationWorkflow, RAGRetrievalWorkflow],
        activities=[
            chunk_episodes,
            embed_memories,
            score_importance,
            upsert_to_vector_db,
            prune_old_memories,
            embed_query,
            vector_search,
            rerank_memories,
        ],
    )
    print(f"🧠 Memory Harness Worker started — polling queue: {TASK_QUEUE}")
    await worker.run()


if __name__ == "__main__":
    asyncio.run(run_worker())

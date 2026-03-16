# NVIDIA RAG Blueprint — Local Deployment

Local deployment of the [NVIDIA RAG Enterprise Blueprint](https://github.com/NVIDIA-AI-Blueprints/rag) on Windows 11 / WSL2, using **NVIDIA-hosted cloud API endpoints** (no local GPU inference).

## What it does

Runs a full Retrieval-Augmented Generation pipeline: upload documents, they get chunked/embedded/indexed into Milvus, then ask natural-language questions against them.

The stack uses:
- **NV-Ingest** for multimodal document extraction
- **Milvus** for vector storage (CPU mode)
- **NVIDIA API Catalog** for all model inference (LLM, embeddings, reranking)

## Architecture (8 containers)

| Container | Purpose | Port |
|-----------|---------|------|
| rag-frontend | Web UI | 8090 |
| rag-server | RAG orchestration API | 8081 |
| ingestor-server | Document ingestion API | 8082 |
| nv-ingest-ms-runtime | Multimodal doc extraction (Ray) | 8265 |
| redis | Task queue for ingestion | 6379 |
| milvus-standalone | Vector database (CPU mode) | 19530 |
| milvus-minio | Object storage | 9010 |
| milvus-etcd | Metadata store | 2379 |

## Quick Start

```bash
# Source environment
set -a && source deploy/compose/.env && set +a

# Create Docker network
docker network create nvidia-rag 2>/dev/null || true

# Start services (in order)
docker compose -f deploy/compose/vectordb.yaml up -d
docker compose -f deploy/compose/docker-compose-ingestor-server.yaml up -d
docker compose -f deploy/compose/docker-compose-rag-server.yaml up -d
```

Then open http://localhost:8090 for the Web UI.

## Prerequisites

- WSL2 with Ubuntu 22.04 (40GB RAM, 12 CPUs allocated)
- Docker and Docker Compose v2.29.1+
- NVIDIA API key (`nvapi-...`) with Docker authenticated to `nvcr.io`

## Upstream

This repo contains deploy configuration files from the [NVIDIA RAG Blueprint](https://github.com/NVIDIA-AI-Blueprints/rag), licensed under Apache 2.0. See [LICENSE-NVIDIA-RAG](LICENSE-NVIDIA-RAG) for the upstream license.

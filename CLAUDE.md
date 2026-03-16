# NVIDIA RAG Blueprint — Local Deployment

This repo deploys the [NVIDIA RAG Enterprise Blueprint](https://github.com/NVIDIA-AI-Blueprints/rag) (Apache 2.0) on a local Windows 11 / WSL2 machine for testing and validation, using **NVIDIA-hosted cloud API endpoints** (no local GPU inference).

## What it does

Runs a full Retrieval-Augmented Generation pipeline: upload documents, they get chunked/embedded/indexed into Milvus, then ask natural-language questions against them. The stack uses NVIDIA's NV-Ingest for document processing, Milvus for vector storage, and NVIDIA API Catalog for all model inference (LLM, embeddings, reranking).

## Architecture (8 containers, cloud NIM mode)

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

## Key files

- `deploy/compose/.env` — all configuration including API keys (git-ignored; copy from `.env.example`)
- `deploy/compose/.env.example` — template config (tracked in git, no secrets)
- `deploy/compose/vectordb.yaml` — Milvus + etcd + MinIO (modified for CPU-only)
- `deploy/compose/docker-compose-ingestor-server.yaml` — NV-Ingest + Redis + ingestor
- `deploy/compose/docker-compose-rag-server.yaml` — RAG server + frontend
- `deploy/compose/observability.yaml` — optional Prometheus/Grafana/Zipkin stack
- `deploy/compose/docker-compose-nemo-guardrails.yaml` — optional NeMo Guardrails
- `deploy/config/` — observability configs (OTel collector, Prometheus, Grafana)

## Deployment docs

- `.dev/deployment/00-progress.md` — current progress tracker (start here)
- `.dev/deployment/01-nvidia-rag-local-guide.md` — detailed local deployment guide
- `.dev/deployment/02-plan.md` — phased implementation plan
- `.dev/deployment/03-observability-plan.md` — observability layer plan
- `.dev/deployment/04-guardrails-plan.md` — guardrails layer plan

## Important notes

- **No local GPU required** — all model inference uses NVIDIA API Catalog (free tier)
- **Rate limits** — free tier ~5 req/s. Ingestion batch params are set conservatively to avoid 429s
- **Milvus runs in CPU mode** — GPU image/config stripped; uses HNSW index instead of GPU_CAGRA
- The `nvidia-rag-reference/` directory is the upstream repo clone, kept as read-only reference
- `deploy/compose/.env` contains all config including `NGC_API_KEY` — source with `set -a && source deploy/compose/.env && set +a` before any `docker compose` command
- `.env` is git-ignored; `.env.example` is the tracked template. Copy and fill in your API key: `cp deploy/compose/.env.example deploy/compose/.env`

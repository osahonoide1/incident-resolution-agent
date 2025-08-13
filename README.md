# Incident Resolution Agent (Supervisor–Worker, RAG, Event Triggers)

## Problem
Recurring infrastructure alerts drive up MTTR and ticket volume. This project demonstrates an agentic architecture that
triages alerts, performs root-cause analysis, and triggers remediation automatically.

## Solution (High-Level)
- **Architecture:** Supervisor–Worker model with persistent memory and RAG.
- **Frameworks:** LangChain (optional), OpenAI tools/function calling (pluggable), FAISS for local vector search,
  FastAPI for integration, and a simple event bus abstraction (Kafka/RabbitMQ ready).
- **Data Flow:** Monitoring alert → Event bus → Supervisor agent → Worker agents (diagnose, remediate) → Ticketing/logging APIs → Resolution.
- **Agentic Patterns:** goal decomposition, tool usage, memory persistence, self-healing retries, failover.

## Repo Structure
```
incident-resolution-agent/
├─ app.py                  # FastAPI app: /ingest_alert, /run_playbook
├─ agents/
│  ├─ supervisor.py        # Supervisor agent orchestration
│  ├─ workers.py           # Diagnostic and remediation workers
│  └─ memory.py            # FAISS-based vector store + simple memory
├─ tools/
│  ├─ monitoring.py        # Monitoring/logging/ticketing API stubs
│  └─ actions.py           # Restart service, scale deployment, etc.
├─ data/
│  └─ kb/                  # Example KB for RAG
├─ tests/
│  └─ test_playbook.py
├─ requirements.txt
├─ .env.example
└─ README.md
```

## Quickstart
1. Create a virtualenv and install requirements:
   ```bash
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and set `OPENAI_API_KEY` (or use a local LLM; see `app.py` fallback mock).
3. Run the API:
   ```bash
   uvicorn app:app --reload --port 8001
   ```
4. Send a sample alert:
   ```bash
   curl -X POST http://127.0.0.1:8001/ingest_alert -H "Content-Type: application/json" -d '{
     "source":"prometheus",
     "severity":"critical",
     "service":"payments-api",
     "message":"5xx error rate above threshold",
     "labels": {"cluster":"prod-a","region":"us-east-1"}
   }'
   ```

## Architecture Notes
- **Supervisor** decomposes the goal into diagnostic and remediation subtasks.
- **Workers** use tools + KB context (RAG via FAISS) to propose and execute steps.
- **Memory** persists prior incidents and outcomes; recent resolutions are re-used.
- **Failover**: if a tool is unavailable, the supervisor falls back to alternate actions or escalates.

## What to Show in Your Portfolio
- Link to this repo and a short Loom clip demoing `/ingest_alert` → automated remediation.
- Include performance notes: e.g., *simulated* MTTR reduction on a test dataset.
- Add unit tests assertions in `tests/test_playbook.py` for reproducibility.
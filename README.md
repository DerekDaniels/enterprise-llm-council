# Derek's Enterprise Grade LLM Council

> A fully local, enterprise-grade multi-agent AI system built on dedicated hardware — zero cloud inference, zero per-token cost, full data sovereignty.

---

## Overview

This repository documents the architecture, implementation, and operational runbook for **Derek's Enterprise Grade LLM Council** — a production-hardened, multi-agent LLM system running entirely on-premises on a Mac Mini (Intel i7, 64GB RAM).

The council uses three specialist agents orchestrated via **CrewAI** and accessible programmatically through the **Claude Agent SDK**, with a full RAG pipeline powered by local embeddings and **Snowflake Cortex Search**, persistent cross-session memory via **TencentDB Agent Memory v2.0**, and RBAC-governed data access across all agents.

---

## Architecture

```
You (natural language query)
        ↓
Claude Agent SDK (programmatic harness — tools, MCP, sessions)
        ↓
Ollama (local LLM inference — native Anthropic API endpoint)
        ↓
CrewAI Agent Council
  ├── Strategic Analyst     → qwen3:14b
  ├── Critical Advisor      → deepseek-r1:14b
  └── Executive Synthesizer → mistral:7b
        ↓
TencentDB Agent Memory v2.0 (127.0.0.1:8420)
  ├── Chat Memory    → Cross-session conversation history
  ├── Skill          → Learned agent capabilities
  ├── LLM-Wiki       → Accumulated domain knowledge
  └── Code-Graph     → Project structure & code understanding
        ↓
RAG Layer (optional)
  └── Snowflake Cortex Search → Hybrid vector + keyword retrieval
```

Everything runs on-device. Zero cloud inference. Zero outbound data.

---

## Agent Council

| Agent | Model | Role |
|---|---|---|
| **Strategic Analyst** | `qwen3:14b` | Analyzes strategic implications, surfaces non-obvious insights, thinks in frameworks |
| **Critical Advisor** | `deepseek-r1:14b` | Challenges assumptions, stress-tests recommendations, identifies risks via chain-of-thought reasoning |
| **Executive Synthesizer** | `mistral:7b` | Translates debate into concise, actionable executive briefs with ROI framing |
| **Embeddings** | `mxbai-embed-large` | Local vector generation — raw text never leaves the device |

---

## Key Features

- **Fully local inference** — Ollama serves all models on-device via its native Anthropic Messages API endpoint (v0.14.0+). No LiteLLM proxy required.
- **Claude Agent SDK integration** — Programmatic agent control via VS Code and CLI, routing directly to local Ollama models
- **Persistent agent memory** — TencentDB Agent Memory v2.0 stores Chat Memory, Skills, LLM-Wiki, and Code-Graph assets across sessions
- **RAG pipeline** — Snowflake Cortex Search ingestion pipeline for document-grounded retrieval (SDS, TDS, formulation libraries)
- **RBAC-governed data access** — Each agent queries only its authorized data scope
- **Enterprise security** — FileVault encryption, SSH key-pair auth, localhost-only service binding, Presidio PII scanning on outputs, Snowflake RSA key-pair auth
- **VS Code integration** — Full Claude Code extension support via Remote SSH

---

## Hardware

| Spec | Value |
|---|---|
| **Machine** | Apple Mac Mini 2018 (A1993) |
| **Processor** | Intel Core i7 8th Gen (6-core) |
| **Memory** | 64GB DDR4 RAM |
| **Storage** | 1TB SSD |
| **Cost** | $550 |
| **Inference** | CPU-only (no GPU) |
| **Session time** | 10–20 min per council session |

> **Upgrade path:** Apple Mac Mini M5 Pro (October 2026) — same architecture, 8–10x faster inference via Metal GPU acceleration on unified memory.

---

## Tech Stack

| Layer | Technology |
|---|---|
| **LLM Runtime** | Ollama |
| **Agent Framework** | CrewAI |
| **SDK Harness** | Claude Agent SDK |
| **Agent Memory** | TencentDB Agent Memory v2.0 |
| **RAG / Vector Search** | Snowflake Cortex Search |
| **Embeddings** | mxbai-embed-large (local) |
| **IDE Integration** | VS Code + Remote SSH + Claude Code extension |
| **PII Scanning** | Microsoft Presidio |
| **Security** | FileVault, SSH key-pair, RSA key-pair (Snowflake) |

---

## Security Architecture

Seven layers of security govern data access and output safety:

```
Physical Layer    → Dedicated hardware, locked environment
Network Layer     → Localhost-only service binding (11434, 4000, 8420)
OS Layer          → FileVault encryption, SSH key-pair only, service accounts
Application Layer → Ollama localhost-only, no hardcoded credentials
Identity Layer    → RSA key-pair auth (Snowflake), Entra ID/AAD integration
Output Layer      → Presidio PII scanning on all agent responses
Audit Layer       → Full query logging with user attribution
```

---

## Project Structure

```
enterprise-llm-council/
├── agents/
│   ├── base_agent.py          # Memory-aware base class
│   ├── orchestrator.py        # Master router with team memory access
│   ├── analyst.py             # Strategic Analyst (qwen3:14b)
│   ├── critic.py              # Critical Advisor (deepseek-r1:14b)
│   └── synthesizer.py         # Executive Synthesizer (mistral:7b)
├── config/
│   ├── models.py              # Model assignments per agent
│   ├── memory_config.py       # TencentDB configuration + ACL rules
│   └── ollama_llm.py          # Ollama LLM wrapper for CrewAI
├── tools/
│   ├── cortex_search.py       # Snowflake Cortex RAG retrieval
│   ├── pii_scanner.py         # Presidio output scanner
│   └── audit_logger.py        # Immutable query audit trail
├── prompts/
│   ├── analyst.txt            # System prompt — Strategic Analyst
│   ├── critic.txt             # System prompt — Critical Advisor
│   └── synthesizer.txt        # System prompt — Executive Synthesizer
├── init/
│   ├── nexus_memory_init.py   # Pre-seeds council with project context
│   └── nexus_memory_update.py # Ongoing memory update helpers
├── voice/
│   └── voice_pipeline.py      # whisper.cpp STT + Kokoro TTS
├── council.py                 # Main council runner (CLI)
├── ask.py                     # Quick query interface
├── CLAUDE.md                  # Claude Agent SDK project context
├── .env.example               # Environment variable template
└── requirements.txt           # Python dependencies
```

---

## Quick Start

### Prerequisites

- macOS (Apple Silicon or Intel)
- [Ollama](https://ollama.com) v0.14.0+
- Python 3.11+
- Node.js 22+
- [Claude Agent SDK](https://www.npmjs.com/package/@anthropic-ai/claude-code)
- Docker Desktop (for TencentDB memory gateway)

### 1. Pull Council Models

```bash
ollama pull qwen3:14b
ollama pull deepseek-r1:14b
ollama pull mistral:7b
ollama pull mxbai-embed-large

# Create Claude Agent SDK compatible alias
ollama cp qwen3:14b claude-3-5-sonnet-20241022
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your configuration
```

```bash
# Add to ~/.zprofile
export ANTHROPIC_BASE_URL=http://localhost:11434
export ANTHROPIC_AUTH_TOKEN=ollama
export ANTHROPIC_API_KEY=""
export ANTHROPIC_MODEL=claude-3-5-sonnet-20241022
export ANTHROPIC_SMALL_FAST_MODEL=mistral:7b
export OLLAMA_NUM_THREADS=6
export OLLAMA_MAX_LOADED_MODELS=1
export CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1
```

### 3. Install Python Dependencies

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. Start TencentDB Memory Gateway

```bash
cd ~/TencentDB-Agent-Memory/deploy/global-images
docker compose up -d

# Verify
curl http://127.0.0.1:8420/health
```

### 5. Seed Project Memory (Optional)

```bash
python init/nexus_memory_init.py
```

### 6. Run a Council Session

```bash
# CLI
python council.py "Should I prioritize AI consulting or SaaS development in Q4?"

# Quick query
python ask.py "What are the tradeoffs between TiDB and PostgreSQL for HTAP workloads?"

# Voice interface
python voice/voice_pipeline.py
```

### 7. Claude Agent SDK (VS Code)

```bash
# In VS Code integrated terminal (Remote SSH → Mac Mini)
source ~/.zprofile
claude --print "Review council.py and suggest Intel CPU optimizations"
```

---

## Voice Interface

The council supports fully local voice interaction:

```
Microphone → whisper.cpp (STT, CPU mode) → Council → Kokoro TTS → Speaker
```

- **STT:** whisper.cpp (`ggml-base.en` model, ~400ms on Intel)
- **TTS:** Kokoro TTS (replaces archived Piper, ONNX runtime)
- **Activation:** Enter key trigger (reliable on Intel CPU hardware)

---

## Memory System

TencentDB Agent Memory v2.0 provides four memory asset types:

| Asset | What It Stores | Example |
|---|---|---|
| **Chat Memory** | Prior Q&A sessions | "Last week's analysis of Nexus pricing" |
| **Skill** | Reusable agent patterns | "MiLB venue pitch framework" |
| **LLM-Wiki** | Accumulated domain knowledge | "Nexus Intelligence architecture overview" |
| **Code-Graph** | Project structure & code | "TiDB per-cap spend query pattern" |

Memory is scoped per agent with ACL governance — the Critical Advisor cannot read the Analyst's private memories.

---

## RAG Pipeline (Snowflake Cortex Search)

For document-grounded retrieval, the council connects to Snowflake Cortex Search:

```
Documents (PDF/DOCX)
    → Snowflake Encrypted Stages
    → PARSE_DOCUMENT (LAYOUT mode)
    → SPLIT_TEXT_RECURSIVE_CHARACTER (512 tokens, 200 overlap)
    → DOCUMENT_CHUNKS table (with metadata + classification)
    → Agent-scoped Cortex Search Services
    → Mac Mini Agent Council (chunks only — raw docs stay in Snowflake)
```

Five RBAC-scoped search services ensure agents only retrieve authorized content.

---

## Performance (Intel i7, 64GB RAM)

| Metric | Value |
|---|---|
| Model load time | 30–60 seconds |
| Tokens/second (14B, Q4) | 6–10 tok/s |
| Council session time | 10–20 minutes |
| Memory recall latency | <500ms |
| Whisper STT latency | ~2–3 seconds |

---

## Roadmap

- [ ] Migrate to Apple Mac Mini M5 Pro (October 2026) — 8–10x inference speedup
- [ ] Expand to 6-agent council on M5 Pro 48GB unified memory
- [ ] Add Nexus Intelligence TiDB + Weaviate RAG pipeline
- [ ] Wake word activation (OpenWakeWord) on Apple Silicon
- [ ] Sigma Computing MCP integration for analytics queries
- [ ] Claude AI Certification (in progress)

---

## Author

**Derek Daniels**
AI Solutions Architect | Data Engineer | Co-Founder, Nexus Intelligence

[LinkedIn](https://linkedin.com/in/DerekDaniels) · [GitHub](https://github.com/DerekDaniels)

---

## License

MIT License — see [LICENSE](LICENSE) for details.

---

*Built on a $550 Mac Mini 2018 from eBay. Runs without a cloud subscription. Gets smarter every session.*

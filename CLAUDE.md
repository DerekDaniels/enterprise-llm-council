# CLAUDE.md — Derek's Enterprise Grade LLM Council

This file provides context for Claude Agent SDK when operating inside this project.

---

## Project Identity

**Name:** Derek's Enterprise Grade LLM Council
**Owner:** Derek Daniels — AI Solutions Architect, Data Engineer, Co-Founder @ Nexus Intelligence
**Purpose:** A fully local, enterprise-grade multi-agent AI council for strategic analysis, technical research, and project advisory — running entirely on-premises with zero cloud inference dependency.

---

## Hardware

- **Machine:** Apple Mac Mini 2018 (A1993) — purchased from eBay for $550
- **Processor:** Intel Core i7 8th Gen (6-core)
- **Memory:** 64GB DDR4 RAM
- **Storage:** 1TB SSD
- **Inference:** CPU-only — no GPU acceleration
- **Expected session time:** 10–20 minutes per full council session

> All services bind to localhost only. Nothing is exposed to the network.

---

## Running the Council

```bash
# Activate virtual environment
cd ~/llm-council
source venv/bin/activate

# Run a full council session
python council.py "Your topic here"

# Quick single query
python ask.py "Your question here"

# Voice interface
python voice/voice_pipeline.py
```

---

## Agent Council

| Agent | Model | Role |
|---|---|---|
| Strategic Analyst | `qwen3:14b` | Strategic frameworks, root cause analysis, non-obvious insights |
| Critical Advisor | `deepseek-r1:14b` | Assumption challenging, risk identification, chain-of-thought |
| Executive Synthesizer | `mistral:7b` | Concise executive briefs, ROI framing, actionable recommendations |

Sequential process: Analyst → Critic → Synthesizer

---

## Key Files

| File | Purpose |
|---|---|
| `council.py` | Main runner — `python council.py "topic"` |
| `ask.py` | Quick query CLI interface |
| `agents/council_agents.py` | CrewAI agent definitions |
| `tasks/council_tasks.py` | Sequential task definitions |
| `config/ollama_llm.py` | Ollama LLM wrapper for CrewAI |
| `config/memory_config.py` | TencentDB Agent Memory configuration |
| `tools/cortex_search.py` | Snowflake Cortex Search RAG retrieval |
| `tools/pii_scanner.py` | Presidio PII output scanner |
| `voice/voice_pipeline.py` | whisper.cpp STT + Kokoro TTS |
| `init/nexus_memory_init.py` | Seeds council with Nexus Intelligence context |
| `.env` | Environment variables (not committed) |

---

## Environment Variables

```bash
# Ollama — Intel CPU optimization
OLLAMA_CONTEXT_LENGTH=32768
OLLAMA_NUM_THREADS=6
OLLAMA_MAX_LOADED_MODELS=1
OLLAMA_NUM_PARALLEL=1

# Claude Agent SDK → local Ollama (native Anthropic API)
ANTHROPIC_BASE_URL=http://localhost:11434
ANTHROPIC_AUTH_TOKEN=ollama
ANTHROPIC_API_KEY=
ANTHROPIC_MODEL=claude-3-5-sonnet-20241022
ANTHROPIC_SMALL_FAST_MODEL=mistral:7b

# Privacy
CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1
CLAUDE_TELEMETRY_DISABLED=1
```

---

## Services & Ports

| Service | Port | Purpose |
|---|---|---|
| Ollama | 11434 | LLM inference (localhost only) |
| TencentDB Memory Gateway | 8420 | Agent memory (localhost only) |
| Docker (TencentDB) | — | Memory gateway containers |

**Startup order:** Ollama → TencentDB (Docker) → Council

---

## Memory System

TencentDB Agent Memory v2.0 provides persistent cross-session memory:

```bash
# Verify memory gateway is running
curl http://127.0.0.1:8420/health

# Seed Nexus Intelligence project context
python init/nexus_memory_init.py

# Add new decisions or learnings
python init/nexus_memory_update.py
```

Memory is scoped per agent. The Executive Synthesizer cannot read the Strategic Analyst's private memories.

---

## Active Projects in Memory

The council's TencentDB memory is pre-seeded with context on:

- **Derek's Enterprise Grade LLM Council** — this project, hardware, architecture, upgrade path
- **Nexus Intelligence** — AI-native hospitality platform, MiLB target market, TiDB/Weaviate stack, transaction-based revenue model
- **Professional context** — BI/data engineering background, Unify Consulting engagements, target roles

---

## Constraints & Guidelines

**DO:**
- Run one model at a time (`OLLAMA_MAX_LOADED_MODELS=1`) — Intel CPU constraint
- Use `max_iter=3` in CrewAI agents to prevent CPU hangs
- Wait 10–20 minutes for full council sessions on Intel hardware
- Source `~/.zprofile` before running claude CLI commands

**DO NOT:**
- Pull models larger than 14B — too slow on Intel CPU without GPU
- Set `OLLAMA_NUM_PARALLEL` > 1 — causes memory thrashing
- Point `ANTHROPIC_BASE_URL` at cloud — all inference must be local
- Commit `.env` file — contains sensitive environment variables
- Hardcode credentials — use environment variables only

---

## Upgrade Path

When migrating to Apple Mac Mini M5 Pro (October 2026):
1. Install Ollama fresh — same commands, Metal GPU acceleration automatic
2. Pull same models — instant load vs. current 30–60 second load time
3. Update `OLLAMA_NUM_THREADS` and remove `OLLAMA_MAX_LOADED_MODELS=1` limit
4. Expand to 6-agent council — headroom for larger models (30B–70B quantized)
5. Enable wake word activation for voice pipeline (OpenWakeWord on Apple Silicon)

---

## Contact

**Derek Daniels**
[LinkedIn](https://linkedin.com/in/DerekDaniels) · [GitHub](https://github.com/DerekDaniels)
Derek.Daniels@Outlook.com · (206) 395-8551

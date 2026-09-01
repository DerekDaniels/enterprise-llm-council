# Graph Report - llm-council  (2026-09-01)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 14 nodes · 15 edges · 5 communities (1 shown, 1 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- council.py
- council_angents.py

## God Nodes (most connected - your core abstractions)
1. `create_council()` - 3 edges
2. `run_council()` - 3 edges
3. `create_tasks()` - 3 edges
4. `get_llm()` - 3 edges
5. `create_council()` - 2 edges

## Surprising Connections (you probably didn't know these)
- `run_council()` --calls--> `create_council()`  [EXTRACTED]
  council.py → agents/council_agents.py
- `run_council()` --calls--> `create_tasks()`  [EXTRACTED]
  council.py → tasks/council_tasks.py
- `create_council()` --calls--> `get_llm()`  [EXTRACTED]
  agents/council_angents.py → config/ollama_llm.py

## Import Cycles
- None detected.

## Communities (5 total, 1 thin omitted)

### Community 0 - "council.py"
Cohesion: 0.60
Nodes (3): create_council(), run_council(), create_tasks()

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Not enough signal to generate questions. This usually means the corpus has no AMBIGUOUS edges, no bridge nodes, no INFERRED relationships, and all communities are tightly cohesive. Add more files or run with --mode deep to extract richer edges._
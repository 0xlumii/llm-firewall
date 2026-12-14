# LLM Prompt Injection Firewall

A containerized FastAPI reverse-proxy firewall that protects upstream LLMs against prompt injections, jailbreaks, and sensitive data leaks, complete with a built-in web chat interface.

## Features
- **Tier 1 (Heuristics):** Regex filtering for instruction-override and system-prompt extraction patterns.
- **Tier 2 (ML Classifier):** Local DeBERTa sequence classifier for detecting prompt injections.
- **Output Guard:** Scrubs PII and blocks canary token leaks.
- **Web UI:** Self-contained chat interface served at http://localhost:8000.

## Quick Start
1. Clone the repository:
   git clone https://github.com/0xlumii/llm-firewall.git
   cd llm-firewall
2. Start with Docker:
   docker compose up -d --build
3. Open http://localhost:8000 in your browser.

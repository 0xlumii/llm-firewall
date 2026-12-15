# LLM Prompt Injection Firewall

A self-contained, Dockerized FastAPI reverse-proxy firewall that protects upstream LLMs against prompt injections, jailbreaks, and sensitive data leaks, complete with a built-in web chat interface and bundled Ollama LLM.

## Features
- **Tier 1 (Heuristics):** Regex filtering for instruction-override and system-prompt extraction patterns.
- **Tier 2 (ML Classifier):** Local DeBERTa sequence classifier for detecting prompt injections.
- **Output Guard:** Scrubs PII and blocks canary token leaks.
- **Bundled LLM & Web UI:** Runs Ollama (qwen2.5:0.5b) and the web chat UI at http://localhost:8000 out of the box.

## Quick Start
1. Clone the repository:
   git clone https://github.com/0xlumii/llm-firewall.git

2. Navigate to the directory -  cd llm-firewall
3. Start the firewall and bundled Ollama container:
   docker compose up -d --build
4. Open http://localhost:8000 in your browser (allow ~1 minute on first boot for qwen2.5:0.5b to finish pulling).

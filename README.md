# Kratos

Autonomous pentesting with Docker sub-agents and a live terminal dashboard.

Kratos is a standalone CLI rewrite inspired by the concept of [hacker-ai](https://github.com/aravind-manoj/hacker-ai). It is not a code fork of that repository — only the core idea (coordinator + Docker sub-agents for autonomous pentesting) carries over.

## Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/)
- Docker Desktop / Docker daemon running
- An LLM API key (Groq, OpenAI, Anthropic, or Google AI Studio)

## Setup

```bash
cd cli
cp .env.example .env
# Edit .env and set an API key for your chosen provider
uv sync
```

## Usage

```bash
# Run a scan (opens live dashboard at http://127.0.0.1:8765)
uv run kratos scan 192.168.1.1

# Multiple targets, custom vectors, JSON output
uv run kratos scan 10.0.0.5,https://example.com \
  --vectors "port scan,web scan" \
  --note "lab environment only" \
  --output results/findings.json

# Headless (no web UI)
uv run kratos scan 192.168.1.1 --no-ui -o findings.json

# Custom dashboard port
uv run kratos scan example.com --port 9000 --no-browser

# Pick LLM provider explicitly
uv run kratos scan 192.168.1.1 --provider openai
uv run kratos scan 192.168.1.1 --provider anthropic
uv run kratos scan 192.168.1.1 --provider openrouter
```

## LLM providers

Kratos auto-detects the provider from your environment. Set **one** provider, or set `LLM_PROVIDER` / `--provider` when multiple providers are configured. Auto-detect priority: **openai → anthropic → google → openrouter → groq → custom**.

| Provider | Env key(s) | Default models (main / sub) |
|----------|------------|-----------------------------|
| `openai` | `OPENAI_API_KEY` | gpt-5-mini / gpt-5.5 (1M context) |
| `anthropic` | `ANTHROPIC_API_KEY` | claude-haiku-4-5 / claude-sonnet-4-6 |
| `google` | `GOOGLE_API_KEY` or `GEMINI_API_KEY` | gemini-3.1-flash-lite / gemini-3.1-pro-preview |
| `openrouter` | `OPENROUTER_API_KEY` | claude-sonnet-4.6 / claude-opus-4.6 (1M context, cyber-focused) |
| `groq` | `GROQ_API_KEY` | openai/gpt-oss-20b / openai/gpt-oss-120b |
| `custom` | `CUSTOM_BASE_URL` (required), `CUSTOM_API_KEY` (optional) | llama3.2 / llama3.2 |

For an OpenAI-compatible server such as Ollama or LM Studio, set `CUSTOM_BASE_URL` to its `/v1` endpoint and optionally set `CUSTOM_API_KEY`. For example, Ollama commonly uses `http://localhost:11434/v1`; LM Studio commonly uses `http://localhost:1234/v1`. Choose models supported by your endpoint with `LLM_MAIN_MODEL` and `LLM_SUB_MODEL`, then run with `--provider custom` (or `LLM_PROVIDER=custom`). The `ollama` and `lmstudio` provider names are also accepted as aliases for `custom`.

Override built-in provider models with `LLM_MAIN_MODEL` and `LLM_SUB_MODEL`.

## Live Dashboard

When a scan starts, a local FastAPI server serves a dashboard with:

- Per sub-agent status, completed steps, and findings
- Live xterm.js terminal output from each Docker sandbox
- WebSocket updates (~500ms refresh)

Press **Ctrl+C** in the terminal to stop the scan and clean up containers.

## Skill-loaded specialists

The main agent coordinates the assessment and delegates hands-on work to
skill-specific sub-agents. Each sub-agent gets its own rendered system prompt,
the baseline testing methodology, and exactly one task-specific skill. The
coordinator creates separate specialists for distinct checks such as SQL
injection, XSS, SSRF, authentication, or asset reconnaissance instead of
bundling broad web or network skill sets.

The main agent can call `list_agent_skills` to see the skill catalog, then
choose one exact `category/name` skill when it calls `create_skill_subagent`.
Each specialist runs its own command and terminal-reading loop and submits its
final report with `report_to_main`. Skill authoring details are in
[`cli/skills/README.md`](cli/skills/README.md).

## Authorization

Only scan systems you own or have explicit written permission to test.

## License & contributing

Kratos is **open source**. You are free to use, modify, and contribute to this project.

Contributions are welcome — open an issue or pull request if you want to improve Kratos.

Licensed under the MIT License.

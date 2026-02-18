# Requirements

## Problem Statement

I need a local agent gateway — similar to OpenClaw — that can:
- Run as a single always-on process on my MacBook Air M4
- Connect to LLM providers (Anthropic, OpenAI, or local models)
- Execute tools (read/write files, search the web, run safe shell commands)
- Load skills (reusable workflows that combine multiple tools)
- Remember context across sessions
- Be controlled via a simple web dashboard or CLI

This is a personal productivity tool, not a production SaaS product.

## Non-Goals (Not Building Yet)

- ❌ Mobile app
- ❌ Multi-user authentication / team features
- ❌ Messaging platform integrations (WhatsApp, Telegram, Discord, etc.)
- ❌ Multi-agent orchestration (running multiple agents that talk to each other)
- ❌ Voice input/output
- ❌ Hardware node control (camera, GPS)
- ❌ Workflow engine (lobster-style pipelines)
- ❌ Public deployment or cloud hosting

## MVP Feature List

These are the minimum features needed for a working v1:

1. **User can start the gateway** — `npm start` launches a single Node.js process that listens on a local port
2. **User can check health** — `GET /health` returns status OK
3. **Agent can read local files** — the `read` tool loads file contents by path
4. **Agent can write local files** — the `write` tool creates or overwrites files safely
5. **Agent can search the web** — the `web_search` tool performs keyword searches and returns results
6. **Agent can fetch web pages** — the `web_fetch` tool retrieves page content from a URL
7. **Agent can run safe shell commands** — the `exec` tool runs whitelisted commands with approval required
8. **Agent can load and use skills** — skills are loaded from `config/` and teach the agent task workflows
9. **User can chat via a basic web UI** — a minimal dashboard at `localhost:3000` for sending messages
10. **Agent remembers context** — conversation history and key facts persist in `.miniclaw/memory/`

## Success Criteria

- I can start the gateway with one command
- I can ask the agent to read a file and it returns the contents
- I can ask the agent to search the web and it returns results
- Shell commands require my approval before executing
- Conversations persist across gateway restarts

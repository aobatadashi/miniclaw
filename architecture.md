# Architecture

## Overview

MiniClaw is a single-process Node.js gateway inspired by OpenClaw. Everything runs inside one long-lived process — there are no separate microservices, databases, or external dependencies (beyond LLM API calls).

## System Diagram

```
┌─────────────────────────────────────────────────────┐
│                     MiniClaw Gateway                │
│                  (single Node.js process)            │
│                                                      │
│  ┌──────────┐   ┌──────────┐   ┌──────────────┐    │
│  │  Web UI   │   │  REST API │   │  CLI Interface│    │
│  └─────┬────┘   └─────┬────┘   └──────┬───────┘    │
│        │              │               │              │
│        └──────────────┼───────────────┘              │
│                       ▼                              │
│              ┌────────────────┐                      │
│              │  Session Manager │                     │
│              │  (routes messages│                     │
│              │   to agent loop) │                     │
│              └────────┬───────┘                      │
│                       ▼                              │
│              ┌────────────────┐                      │
│              │   Agent Loop    │                      │
│              │  (prompt build, │                      │
│              │   LLM call,     │                      │
│              │   tool dispatch) │                      │
│              └───┬────────┬───┘                      │
│                  │        │                           │
│          ┌───────┘        └────────┐                 │
│          ▼                         ▼                  │
│  ┌──────────────┐        ┌──────────────┐            │
│  │  Tool Registry │        │ Skill Loader  │            │
│  │  (read, write, │        │ (summarize,   │            │
│  │   exec, web_   │        │  github, etc.) │            │
│  │   search, etc.) │        └──────────────┘            │
│  └──────┬───────┘                                    │
│         ▼                                            │
│  ┌──────────────┐   ┌──────────────┐                │
│  │  LLM Router   │   │ Memory Store  │                │
│  │  (Anthropic,   │   │ (.miniclaw/   │                │
│  │   OpenAI,      │   │  memory/)     │                │
│  │   Ollama)      │   └──────────────┘                │
│  └──────────────┘                                    │
└─────────────────────────────────────────────────────┘

         ▼               ▼                ▼
   ┌──────────┐   ┌──────────┐   ┌──────────────┐
   │ LLM APIs  │   │Local Files│   │   Web/APIs   │
   │(Anthropic, │   │(your disk)│   │ (search,     │
   │ OpenAI,    │   │           │   │  fetch)      │
   │ Ollama)    │   │           │   │              │
   └──────────┘   └──────────┘   └──────────────┘
```

## Components

### Gateway Server
- Single Express.js HTTP server on `localhost:3000`
- Serves the web dashboard (static HTML) and the REST API
- Manages startup, shutdown, and health checks

### Session Manager
- Routes incoming messages to the correct conversation
- Maintains conversation history per session
- Handles session creation, listing, and cleanup

### Agent Loop
- The core orchestration cycle: receive message → build prompt → call LLM → parse response → dispatch tool calls → repeat
- Assembles the full prompt: system instructions + conversation history + tool schemas + skill instructions + memory context
- Runs until the LLM responds with a final message (no more tool calls)

### Tool Registry
- Loads tool definitions from `config/tools.json`
- Enforces the allow/deny list — tools not on the allow list cannot be called
- Each tool is a TypeScript module in `src/tools/` that exports a `run()` function
- Tools receive structured input and return structured output

### Skill Loader
- Loads skill definitions (markdown instruction files) from `src/skills/`
- Skills are injected into the system prompt to teach the agent workflows
- Controlled by the `skills.allow` list in `config/agent.json`

### LLM Router
- Manages connections to LLM providers (Anthropic, OpenAI, Ollama)
- Routes requests based on `config/agent.json` settings (primary model + fallbacks)
- Handles API key rotation, rate limiting, and error retry with backoff

### Memory Store
- Persists key facts and conversation summaries to `.miniclaw/memory/`
- Uses simple JSON files (no database required)
- Loaded into the agent prompt at session start for continuity

## Data Flow (Single Request)

1. User sends a message via Web UI or API
2. Session Manager finds or creates a session
3. Agent Loop builds the prompt (system + history + tools + skills + memory)
4. LLM Router sends the prompt to the configured model
5. LLM responds — either a final message or a tool call
6. If tool call: Tool Registry validates and executes it, result goes back to step 3
7. If final message: response is returned to the user and saved to session history
8. Memory Store extracts and persists any key facts from the conversation

## Technology Choices

| Component | Technology | Why |
|---|---|---|
| Runtime | Node.js 18+ | Same as OpenClaw; large ecosystem, async-friendly |
| Language | TypeScript (strict) | Type safety catches errors early |
| HTTP Server | Express.js | Simple, well-documented, minimal setup |
| LLM SDK | @anthropic-ai/sdk, openai | Official SDKs for Anthropic and OpenAI |
| Storage | JSON files | No database to install or manage |
| Testing | Vitest | Fast, TypeScript-native test runner |

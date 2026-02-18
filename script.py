
# Generate all project documents

# 1. .cursorrules
cursorrules = """# Project Rules for Cursor AI

## About the Developer
- I am a no-code engineer. I do NOT write code myself.
- I use Cursor Ultra as my development environment on a MacBook Air M4 (32 GB RAM).
- Explain every change in plain, non-technical language.
- Never assume I understand programming jargon — define it briefly inline.

## How to Behave
- Always show diffs and explain what each change does in simple terms.
- Never change more than 2–3 files at a time unless I explicitly ask.
- After every change, tell me the exact terminal command(s) to run to test it.
- If something might break, warn me BEFORE making the change.
- If you're unsure about something, ask me — don't guess.

## Project Context
- This repo is an OpenClaw-like autonomous agent gateway built with Node.js + TypeScript.
- Architecture: single Node process (Gateway) that manages tools, skills, memory, and sessions.
- Always read docs/requirements.md and docs/architecture.md before proposing changes.
- Check TODO.md before suggesting new work — the next task is already listed there.

## Prompt Patterns I Use
- **"Plan"**: Read docs/requirements.md and TODO.md. Propose a very small next task that fits in 30 minutes and touches at most 2–3 files. Then wait for my approval.
- **"Do"**: Implement ONLY the approved task. Show diffs, explain in simple language, and give me exact commands to run to test it.
- **"Review"**: Review the changes for bugs or missing pieces. Fix only those, then re-list test steps.

## Code Style
- Use TypeScript strict mode.
- Prefer small, single-purpose functions.
- Add JSDoc comments explaining what each function does (for my benefit).
- Use meaningful variable and function names (no abbreviations).
- Every new feature needs at least one test.

## Safety
- NEVER run destructive commands (rm -rf, DROP TABLE, etc.) without explicit approval.
- NEVER commit or push to git without my say-so.
- NEVER modify .env or any file containing API keys.
- Always respect the tool allow/deny lists in config/tools.json.
"""

# 2. README.md
readme = """# MiniClaw — Local Agent Gateway

MiniClaw is an OpenClaw-inspired autonomous agent gateway that runs as a single Node.js process on your local machine. It connects to LLM providers, executes tools (file read/write, web search, shell commands), loads skills (reusable task workflows), and manages sessions and memory — all from one lightweight service.

## Quick Start

1. **Clone this repo**
   ```bash
   git clone https://github.com/YOUR_USERNAME/miniclaw.git
   cd miniclaw
   ```

2. **Install Node.js 18+** (if not installed)
   - Download from [nodejs.org](https://nodejs.org) or run `brew install node`

3. **Install dependencies**
   ```bash
   npm install
   ```

4. **Copy the environment template and add your API keys**
   ```bash
   cp .env.example .env
   # Open .env in a text editor and paste your Anthropic/OpenAI keys
   ```

5. **Start the gateway in development mode**
   ```bash
   npm run dev
   ```

6. **Verify it's running**
   - Open your browser to `http://localhost:3000/health`
   - You should see `{ "status": "ok" }`

7. **Open the dashboard** (once built)
   - Navigate to `http://localhost:3000/`

## Project Structure

```
miniclaw/
├── src/                    # All source code
│   ├── gateway/            # Main gateway server
│   ├── tools/              # Tool implementations (read, write, exec, etc.)
│   ├── skills/             # Skill definitions and loader
│   ├── memory/             # Session memory and persistence
│   └── config/             # Config loader and validation
├── docs/                   # Project documentation
│   ├── requirements.md     # What we're building and why
│   ├── architecture.md     # How the system fits together
│   ├── tools-and-skills.md # Reference table of all tools and skills
│   ├── security.md         # Security rules and safeguards
│   ├── costs-and-models.md # Model selection and budget tracking
│   └── journal.md          # Session-by-session build log
├── config/                 # Runtime configuration files
│   ├── agent.json          # Main agent configuration
│   └── tools.json          # Tool allow/deny lists
├── .miniclaw/              # Runtime state (auto-created, gitignored)
│   ├── memory/             # Persistent memory store
│   ├── logs/               # Session logs
│   └── sessions/           # Active session data
├── .env.example            # Environment variable template
├── .cursorrules            # Cursor AI behavior rules
├── TODO.md                 # Task tracker (Now / Next / Later / Done)
├── package.json            # Node.js project manifest
└── tsconfig.json           # TypeScript configuration
```

## Documentation

| Document | What It Covers |
|---|---|
| [docs/requirements.md](docs/requirements.md) | Problem statement, non-goals, and MVP feature list |
| [docs/architecture.md](docs/architecture.md) | System components and how they connect |
| [docs/tools-and-skills.md](docs/tools-and-skills.md) | Every tool and skill with descriptions and risk levels |
| [docs/security.md](docs/security.md) | Non-negotiable security rules |
| [docs/costs-and-models.md](docs/costs-and-models.md) | Model choices, routing strategy, and budget limits |
| [docs/journal.md](docs/journal.md) | Build log — what was done each session |
| [TODO.md](TODO.md) | Current task backlog |

## Tech Stack

- **Runtime**: Node.js 18+ with TypeScript
- **LLM Providers**: Anthropic (Claude), OpenAI, local models via Ollama
- **Storage**: Local JSON files in `.miniclaw/` directory
- **Testing**: Vitest
"""

# 3. docs/requirements.md
requirements = """# Requirements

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
"""

# 4. docs/architecture.md
architecture = """# Architecture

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
"""

# 5. docs/tools-and-skills.md
tools_and_skills = """# Tools and Skills Reference

## What's the Difference?

- **Tools are capabilities** — they determine whether the agent *can* do something (read files, run commands, search the web).
- **Skills are knowledge** — they teach the agent *how to combine tools* to accomplish higher-level tasks (summarize a document, manage GitHub repos).

A skill without the required tools enabled is useless. Tools are the real permission switches.

## Tools

### Layer 1 — Core Capabilities (MVP)

These are the essential tools. Most features depend on them.

| Type | Name | What It Does | Risk Level | MVP? |
|---|---|---|---|---|
| Tool | `read` | Read local files by path | Low | ✅ |
| Tool | `write` | Create or overwrite local files | Medium | ✅ |
| Tool | `edit` | Make structured edits to existing files | Medium | ✅ |
| Tool | `exec` | Run shell commands (requires approval) | **Very High** | ✅ |
| Tool | `process` | List, monitor, and kill background processes | Medium | ❌ |
| Tool | `web_search` | Perform keyword web searches | Low | ✅ |
| Tool | `web_fetch` | Fetch and read web page content | Medium | ✅ |

### Layer 2 — Advanced Capabilities (Post-MVP)

Enable these as needed once the core is working.

| Type | Name | What It Does | Risk Level | MVP? |
|---|---|---|---|---|
| Tool | `browser` | Control a headless browser (click, type, screenshot) | High | ❌ |
| Tool | `image` | Analyze and understand images | Low | ❌ |
| Tool | `memory_search` | Search persistent memory for past context | Medium | ❌ |
| Tool | `memory_get` | Retrieve specific memory entries | Medium | ❌ |
| Tool | `sessions_list` | List active conversation sessions | Low | ❌ |
| Tool | `sessions_history` | View history of a specific session | Medium | ❌ |
| Tool | `sessions_send` | Send a message to another session | High | ❌ |
| Tool | `sessions_spawn` | Spawn a sub-agent in a new session | High | ❌ |
| Tool | `session_status` | Check status of a session | Low | ❌ |
| Tool | `message` | Send messages to external platforms | **Very High** | ❌ |
| Tool | `cron` | Schedule recurring tasks | High | ❌ |
| Tool | `gateway` | Restart/manage the gateway itself | High | ❌ |
| Tool | `agents_list` | List available agent identities | Low | ❌ |

### Blocked Tools (Not Implementing)

| Type | Name | Why Blocked |
|---|---|---|
| Tool | `nodes` | Hardware control (camera, GPS) — no use case |
| Tool | `canvas` | Visual workspace — not needed for CLI/web |
| Tool | `llm_task` | Workflow engine step — not building workflows yet |
| Tool | `lobster` | Workflow engine — not building workflows yet |

## Skills

### MVP Skills

| Type | Name | What It Does | Required Tools | Risk Level |
|---|---|---|---|---|
| Skill | `summarize` | Summarize documents, conversations, or web pages | `read`, `web_fetch` | Low |
| Skill | `weather` | Get current weather and forecasts | `web_search`, `web_fetch` | Low |
| Skill | `healthcheck` | Check system and gateway health status | `exec` | Low |

### Post-MVP Skills

| Type | Name | What It Does | Required Tools | Risk Level |
|---|---|---|---|---|
| Skill | `github` | Manage GitHub repos, PRs, issues via `gh` CLI | `exec` | Medium |
| Skill | `obsidian` | Organize notes in an Obsidian vault | `read`, `write` | Low |
| Skill | `gog` | Google Workspace (Gmail, Calendar, Tasks, Drive) | `exec` | Medium |
| Skill | `session-logs` | Search and analyze past conversations | `read` | Low |
| Skill | `tmux` | Manage multiple terminal sessions | `exec` | Low |
| Skill | `clawhub` | Browse and install community skills | `exec`, `web_fetch` | Low |
| Skill | `skill-creator` | Create new custom skills | `write` | Low |
| Skill | `coding-agent` | Delegate coding tasks to other AI tools | `exec` | Medium |
| Skill | `blogwatcher` | Monitor RSS feeds for new content | `web_fetch` | Low |

### Not Planning to Use

| Skill | Why Skipping |
|---|---|
| `1password` | All-or-nothing vault access — too risky |
| `wacli`, `imsg`, `bird` | Social/messaging platform control — prefer manual |
| `food-order`, `ordercli` | Food delivery — not a priority |
| `openhue`, `eightctl` | Smart home — no devices |
| `voice-call` | Voice calls — not needed |
| `spotify-player`, `sonoscli`, `blucli` | Music control — not a priority |

## Tool Groups (Shortcuts for Config)

| Group | Includes |
|---|---|
| `group:fs` | `read`, `write`, `edit`, `apply_patch` |
| `group:web` | `web_search`, `web_fetch` |
| `group:memory` | `memory_search`, `memory_get` |
| `group:sessions` | `sessions_list`, `sessions_history`, `sessions_send`, `sessions_spawn`, `session_status` |
| `group:automation` | `cron`, `gateway` |
"""

# 6. docs/security.md
security = """# Security Rules

## Philosophy

MiniClaw runs on your personal machine with access to your files and API keys. Every tool you enable expands what the agent can do — including things you didn't intend. These rules are non-negotiable.

## Non-Negotiable Rules

### 1. Shell Command Approval Required
The `exec` tool must **always** require human approval before running any command. Never set `permissionMode: "bypassPermissions"` — that's how agents delete files, install malware, or burn through API credits.

```json
"approvals": {
  "exec": { "enabled": true }
}
```

Even if approval is annoying, it's your last line of defense against prompt injection attacks and AI misjudgments.

### 2. Tool Allow-List Only
Only explicitly enabled tools can be called. The `config/tools.json` file uses an allow-list — anything not listed is blocked by default. Never use a deny-list approach (where everything is allowed unless blocked).

```json
"tools": {
  "allow": ["read", "write", "edit", "web_search", "web_fetch", "exec"],
  "deny": ["nodes", "canvas", "llm_task", "lobster", "message"]
}
```

### 3. Skill Whitelist Mode
Bundled skills auto-load by default in OpenClaw. MiniClaw should use whitelist mode — only skills you explicitly list in `config/agent.json` are active.

```json
"skills": {
  "allowBundled": ["summarize", "weather", "healthcheck"]
}
```

### 4. Run in a Restricted Environment
For experimentation, consider:
- A **dedicated user account** on your Mac with limited file access
- A **UTM virtual machine** (free for Mac) so the agent can't touch your real files
- At minimum, set a working directory and don't give the agent access to `~/`, `/etc/`, or system directories

### 5. API Key and Cost Limits
- Store API keys in `.env` only — never in config files or code
- Set spending limits on your Anthropic and OpenAI accounts:
  - Anthropic: console.anthropic.com → Settings → Limits
  - OpenAI: platform.openai.com → Settings → Limits
- Configure a daily budget cap in `config/agent.json` (see docs/costs-and-models.md)
- The `.env` file is gitignored — never commit it

### 6. Git Safety
- Never let the agent commit or push to git without your explicit approval
- Add `.env`, `.miniclaw/`, and `node_modules/` to `.gitignore`
- Review all diffs before committing

## Threat Model

| Threat | Mitigation |
|---|---|
| Agent runs destructive shell command (`rm -rf /`) | `exec` approval required for every command |
| Prompt injection via web content | Agent can only call whitelisted tools; exec requires approval |
| API key leaked in code or logs | Keys only in `.env` (gitignored); never logged |
| Runaway API costs | Daily budget cap in config; provider-level spending limits |
| Agent modifies its own config to escalate permissions | Config files are read-only at startup; changes require restart |
| Third-party skill contains malicious code | Only install skills from trusted sources; review code first |

## File Permissions Checklist

```bash
# Make sure .env is not world-readable
chmod 600 .env

# Make sure .miniclaw directory is private
chmod 700 .miniclaw/

# Verify .gitignore includes sensitive paths
cat .gitignore  # Should include: .env, .miniclaw/, node_modules/
```

## Emergency Procedures

If the agent does something unexpected:
1. **Kill the process immediately**: `Ctrl+C` or `pkill -f miniclaw`
2. **Check what changed**: `git diff` to see file modifications
3. **Revert if needed**: `git checkout .` to undo all uncommitted changes
4. **Review logs**: check `.miniclaw/logs/` for what the agent did
5. **Tighten config**: remove the tool or skill that caused the issue from the allow list
"""

# 7. docs/costs-and-models.md
costs_and_models = """# Costs and Model Configuration

## Model Strategy

Following OpenClaw's cost-optimization pattern, MiniClaw uses a tiered model approach:

| Role | Model | Provider | Why | Approx. Cost |
|---|---|---|---|---|
| **Default (90% of tasks)** | Claude 3.5 Haiku | Anthropic | Fast, cheap, handles most simple tasks | ~$0.25/M input, $1.25/M output |
| **Complex reasoning (10%)** | Claude Sonnet 4 | Anthropic | Multi-step reasoning, code generation, analysis | ~$3/M input, $15/M output |
| **Fallback / offline** | Llama 3.3 (8B) | Ollama (local) | Free, runs on MacBook Air M4, no API calls needed | $0 |

## How Model Routing Works

The agent config specifies a primary model and fallbacks:

```json
{
  "model": {
    "primary": "anthropic/claude-3-5-haiku-20241022",
    "fallbacks": [
      "anthropic/claude-sonnet-4-20250514",
      "ollama/llama3.3"
    ]
  }
}
```

- **Primary model** handles all requests by default
- **Fallbacks** activate when the primary is rate-limited, down, or when a task is flagged as complex
- **Local model** (Ollama) works offline and costs nothing — good for testing and simple tasks

## Monthly Budget Estimates

Based on moderate personal use (~100-200 messages/day):

| Usage Level | Estimated Calls/Month | Estimated Cost |
|---|---|---|
| Light (testing, learning) | < 1,000 | $1–3 |
| Moderate (daily use) | 1,000–5,000 | $3–8 |
| Heavy (automation + daily use) | 5,000–15,000 | $8–25 |

## Budget Controls

### In MiniClaw Config (`config/agent.json`)

```json
{
  "budget": {
    "dailyLimitUSD": 2.00,
    "monthlyLimitUSD": 25.00,
    "alertAtPercentage": 80
  }
}
```

### At the Provider Level

- **Anthropic**: console.anthropic.com → Settings → Spending Limits → set a hard monthly cap
- **OpenAI**: platform.openai.com → Settings → Billing → Usage limits → set a hard cap

Always set both — the provider-level cap is your safety net if the app-level budget check fails.

## Running a Local Model (Free Tier)

If you want to experiment without spending anything:

1. Install Ollama: `brew install ollama`
2. Pull a model: `ollama pull llama3.3`
3. Start Ollama: `ollama serve`
4. Set MiniClaw's primary model to `ollama/llama3.3`

The MacBook Air M4 with 32 GB RAM can run 7B–8B parameter models comfortably. Larger models (13B+) will be slow.

## Cost Tracking

At the end of each week, check your actual spending:
- Anthropic: console.anthropic.com → Usage
- OpenAI: platform.openai.com → Usage

Log the numbers in this file so you can spot trends:

| Week | Anthropic | OpenAI | Ollama | Total |
|---|---|---|---|---|
| Week 1 | — | — | $0 | — |
| Week 2 | — | — | $0 | — |
"""

# 8. TODO.md
todo = """# TODO — MiniClaw Task Tracker

## 🔴 Now (Current Sprint)

- [ ] **Slice 1: Basic gateway shell** — Create a minimal Node/TS app with `npm start` that loads config from `config/agent.json` and exposes a `/health` endpoint. Goal: `npm start` runs and logs "MiniClaw gateway online."
- [ ] **Project scaffolding** — Set up `package.json`, `tsconfig.json`, folder structure (`src/`, `config/`, `.miniclaw/`), and install core dependencies (Express, TypeScript, ts-node).

## 🟡 Next (After Current Sprint)

- [ ] **Slice 2a: Read tool** — Implement the `read` tool that loads file contents by path. Add basic path validation (no reading outside project root).
- [ ] **Slice 2b: Write tool** — Implement the `write` tool that creates or overwrites files. Add safety checks (no writing to `.env`, `node_modules/`, or system dirs).
- [ ] **Slice 2c: Web search tool** — Implement `web_search` using a search API (SerpAPI, Brave Search, or similar). Returns top 5 results with title, URL, snippet.
- [ ] **Slice 2d: Web fetch tool** — Implement `web_fetch` that retrieves and cleans web page content from a URL.
- [ ] **Slice 3: Exec tool with approval** — Implement `exec` that runs shell commands but requires approval via the API before executing.
- [ ] **Slice 4: Tool registry** — Build the tool registry that loads `config/tools.json`, enforces the allow/deny list, and dispatches tool calls to the correct module.

## 🔵 Later (Backlog)

- [ ] **Agent loop** — Build the core loop: receive message → build prompt → call LLM → parse tool calls → dispatch → repeat until final response.
- [ ] **LLM router** — Connect to Anthropic API with the SDK. Support primary model + fallback chain.
- [ ] **Skill loader** — Load skill markdown files from `src/skills/` and inject into the system prompt.
- [ ] **Summarize skill** — First skill: reads files or web pages and writes a summary.
- [ ] **Weather skill** — Fetch weather data and format a brief report.
- [ ] **Memory store** — Persist key facts and conversation summaries to `.miniclaw/memory/` as JSON.
- [ ] **Basic web UI** — Minimal chat interface at `localhost:3000` (HTML + fetch API, no framework).
- [ ] **Config + safety** — Implement budget checks, daily cost limits, and "safe mode" CLI flag.
- [ ] **Model routing** — Add logic to route complex tasks to the expensive model and simple tasks to the cheap model.
- [ ] **Session management** — Support multiple concurrent conversations with isolated history.

## ✅ Done

| Task | Date |
|---|---|
| Created project documentation (README, requirements, architecture, tools-and-skills, security, costs-and-models, .cursorrules, TODO, journal) | 2026-02-16 |
"""

# 9. docs/journal.md
journal = """# Build Journal

Record of each work session — what was built, files touched, and open questions.

---

## Session 1 — 2026-02-16

**What happened:**
- Created all project documentation from scratch
- Set up the document structure for the MiniClaw project
- Defined MVP scope, architecture, tool/skill reference, security rules, cost model, and task backlog

**Files created:**
- `.cursorrules`
- `README.md`
- `docs/requirements.md`
- `docs/architecture.md`
- `docs/tools-and-skills.md`
- `docs/security.md`
- `docs/costs-and-models.md`
- `docs/journal.md`
- `TODO.md`
- `.env.example`
- `config/agent.json`
- `config/tools.json`

**Open questions:**
- What should the project be named? (Using "MiniClaw" as placeholder — rename if you prefer something else)
- CLI-first or web dashboard-first?
- Which search API for `web_search`? (SerpAPI, Brave Search, Tavily, or Google Custom Search)

**Next session goal:**
- Slice 1: Scaffold the Node/TS project and get `npm start` → `/health` endpoint working
"""

# 10. .env.example
env_example = """# ==============================================
# MiniClaw Environment Variables
# ==============================================
# Copy this file to .env and fill in your values.
# NEVER commit the .env file to git.
# ==============================================

# --- LLM Provider API Keys ---

# Anthropic (Claude) — get yours at https://console.anthropic.com
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# OpenAI (GPT) — get yours at https://platform.openai.com/api-keys
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# OpenRouter (optional, aggregates many models) — https://openrouter.ai/keys
OPENROUTER_API_KEY=sk-or-xxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# --- Local Model (Ollama) ---

# Ollama runs locally, no API key needed. Just install and start it:
#   brew install ollama
#   ollama pull llama3.3
#   ollama serve
OLLAMA_BASE_URL=http://localhost:11434

# --- Web Search API (pick one) ---

# Brave Search API — https://api.search.brave.com/
BRAVE_SEARCH_API_KEY=BSAxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# SerpAPI (Google results) — https://serpapi.com/
# SERPAPI_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Tavily (AI-optimized search) — https://tavily.com/
# TAVILY_API_KEY=tvly-xxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# --- Server Config ---

PORT=3000
NODE_ENV=development

# --- Budget Limits (backup, also set in config/agent.json) ---

DAILY_BUDGET_USD=2.00
MONTHLY_BUDGET_USD=25.00
"""

# 11. config/agent.json
agent_json = """{
  "name": "MiniClaw",
  "version": "0.1.0",
  "description": "OpenClaw-inspired local agent gateway",

  "gateway": {
    "port": 3000,
    "host": "localhost",
    "mode": "local"
  },

  "model": {
    "primary": "anthropic/claude-3-5-haiku-20241022",
    "fallbacks": [
      "anthropic/claude-sonnet-4-20250514",
      "ollama/llama3.3"
    ]
  },

  "tools": {
    "configPath": "./config/tools.json"
  },

  "skills": {
    "allowBundled": [
      "summarize",
      "weather",
      "healthcheck"
    ],
    "skillsDirectory": "./src/skills"
  },

  "memory": {
    "enabled": true,
    "storagePath": "./.miniclaw/memory",
    "maxEntriesPerSession": 100
  },

  "sessions": {
    "storagePath": "./.miniclaw/sessions",
    "maxHistoryMessages": 50
  },

  "budget": {
    "dailyLimitUSD": 2.00,
    "monthlyLimitUSD": 25.00,
    "alertAtPercentage": 80
  },

  "logging": {
    "level": "info",
    "directory": "./.miniclaw/logs"
  },

  "approvals": {
    "exec": { "enabled": true },
    "message": { "enabled": true }
  }
}
"""

# 12. config/tools.json
tools_json = """{
  "description": "Tool allow/deny configuration for MiniClaw. Only tools in the 'allow' list can be called by the agent.",

  "allow": [
    "read",
    "write",
    "edit",
    "exec",
    "web_search",
    "web_fetch"
  ],

  "deny": [
    "apply_patch",
    "process",
    "browser",
    "canvas",
    "image",
    "memory_search",
    "memory_get",
    "sessions_list",
    "sessions_history",
    "sessions_send",
    "sessions_spawn",
    "session_status",
    "message",
    "nodes",
    "cron",
    "gateway",
    "agents_list",
    "llm_task",
    "lobster"
  ],

  "groups": {
    "fs": ["read", "write", "edit", "apply_patch"],
    "web": ["web_search", "web_fetch"],
    "memory": ["memory_search", "memory_get"],
    "sessions": ["sessions_list", "sessions_history", "sessions_send", "sessions_spawn", "session_status"],
    "automation": ["cron", "gateway"]
  },

  "notes": "Start with core tools only (Layer 1). Move tools from 'deny' to 'allow' as you implement and need them. See docs/tools-and-skills.md for the full reference."
}
"""

# 13. .gitignore
gitignore = """# Dependencies
node_modules/

# Environment variables (contains API keys)
.env

# Runtime state
.miniclaw/

# Build output
dist/

# OS files
.DS_Store
Thumbs.db

# Editor files
.vscode/
*.swp
*.swo

# TypeScript
*.tsbuildinfo
"""

# 14. package.json
package_json = """{
  "name": "miniclaw",
  "version": "0.1.0",
  "description": "OpenClaw-inspired local agent gateway",
  "main": "dist/index.js",
  "scripts": {
    "dev": "ts-node src/index.ts",
    "build": "tsc",
    "start": "node dist/index.js",
    "test": "vitest",
    "lint": "tsc --noEmit"
  },
  "keywords": ["agent", "gateway", "llm", "tools", "skills"],
  "license": "MIT",
  "dependencies": {
    "@anthropic-ai/sdk": "^0.30.0",
    "dotenv": "^16.4.0",
    "express": "^4.18.0",
    "openai": "^4.70.0"
  },
  "devDependencies": {
    "@types/express": "^4.17.0",
    "@types/node": "^20.0.0",
    "ts-node": "^10.9.0",
    "typescript": "^5.3.0",
    "vitest": "^1.0.0"
  }
}
"""

# 15. tsconfig.json
tsconfig_json = """{
  "compilerOptions": {
    "target": "ES2022",
    "module": "commonjs",
    "lib": ["ES2022"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist", ".miniclaw"]
}
"""

# Save all files
files = {
    ".cursorrules": cursorrules,
    "README.md": readme,
    "docs/requirements.md": requirements,
    "docs/architecture.md": architecture,
    "docs/tools-and-skills.md": tools_and_skills,
    "docs/security.md": security,
    "docs/costs-and-models.md": costs_and_models,
    "TODO.md": todo,
    "docs/journal.md": journal,
    ".env.example": env_example,
    "config/agent.json": agent_json,
    "config/tools.json": tools_json,
    ".gitignore": gitignore,
    "package.json": package_json,
    "tsconfig.json": tsconfig_json,
}

import os
for path, content in files.items():
    dir_name = os.path.dirname(path)
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)
    with open(path, 'w') as f:
        f.write(content.strip() + '\n')

print(f"✅ Generated {len(files)} files:")
for path in files:
    size = os.path.getsize(path)
    print(f"  {path:30s} ({size:,} bytes)")

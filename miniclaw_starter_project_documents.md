# MiniClaw — Complete Starter Files

All 15 documents for your OpenClaw-style agent gateway project, built specifically for a non-coder working in Cursor Ultra on a MacBook Air M4 (32 GB RAM).

## Download

The complete starter kit is packaged as a zip file. Unzip it, open the `miniclaw/` folder in Cursor (File → Open Folder), and you're ready for Slice 1.



***

## File Inventory (15 files)

| File | Purpose | Size |
|---|---|---|
| `.cursorrules` | Tells Cursor AI how to behave for this project | 2 KB |
| `README.md` | Project overview + quick start guide | 3.7 KB |
| `docs/requirements.md` | Problem statement, non-goals, MVP features | 2.3 KB |
| `docs/architecture.md` | System diagram + component descriptions | 6.9 KB |
| `docs/tools-and-skills.md` | Reference table of all 25 tools and 53 skills | 4.7 KB |
| `docs/security.md` | Non-negotiable security rules and threat model | 3.7 KB |
| `docs/costs-and-models.md` | Model tiers, budget limits, cost tracking | 2.7 KB |
| `docs/journal.md` | Session-by-session build log (template started) | 1 KB |
| `TODO.md` | Task backlog organized as Now / Next / Later / Done | 2.7 KB |
| `.env.example` | Template for API keys and environment variables | 1.4 KB |
| `config/agent.json` | Main agent configuration (models, skills, budget) | 1 KB |
| `config/tools.json` | Tool allow/deny list | 1 KB |
| `package.json` | Node.js project manifest with scripts | 677 B |
| `tsconfig.json` | TypeScript configuration | 458 B |
| `.gitignore` | Keeps `.env`, `.miniclaw/`, and `node_modules/` out of git | 226 B |

***

## What Each File Does

### `.cursorrules` — Your Cursor AI Behavior File



This file lives in your project root and tells Cursor how to work with you. Key rules it enforces:[^1]

- **Explains you're a non-coder** — Cursor will use plain language, not jargon
- **Limits changes to 2–3 files at a time** — prevents one-shot disasters that ruin projects
- **Requires test commands** — after every change, Cursor tells you exactly what to run
- **Defines the three prompt patterns**: "Plan" (propose a small task), "Do" (implement it), "Review" (check for bugs)
- **Safety rules** — never run destructive commands, never commit without your approval, never touch `.env`

### `README.md` — Project Overview



One-paragraph description of MiniClaw, a 7-step quick start guide, the full folder structure, and links to all docs. This is the first thing Cursor reads when it needs project context.

### `docs/requirements.md` — What We're Building



Contains four critical sections:
- **Problem statement**: a local agent gateway that runs on your Mac, connects to LLMs, executes tools, and loads skills[^2]
- **Non-goals**: explicitly lists what you're NOT building (no mobile app, no multi-user auth, no messaging integrations, no voice, no workflow engine)
- **MVP feature list**: 10 concrete "user can X" items[^1]
- **Success criteria**: how to know when MVP is done

### `docs/architecture.md` — System Diagram



The architecture mirrors OpenClaw's single-process design — one Node.js process (the Gateway) that manages everything. Components documented:[^2]

- **Gateway Server**: Express.js on localhost:3000
- **Session Manager**: routes messages to the correct conversation
- **Agent Loop**: the core cycle — receive message → build prompt → call LLM → parse response → dispatch tools → repeat
- **Tool Registry**: loads `config/tools.json`, enforces allow/deny lists[^3]
- **Skill Loader**: injects skill instructions into the system prompt[^4]
- **LLM Router**: manages Anthropic, OpenAI, and Ollama connections with fallback chains[^5]
- **Memory Store**: persists key facts as JSON files in `.miniclaw/memory/`

Includes a full ASCII system diagram showing how Client → Gateway → LLM → Tools/Skills → File system/Web/APIs connects.

### `docs/tools-and-skills.md` — Complete Reference Tables



Built from OpenClaw's actual 25 tools and 53 bundled skills. Organized into:[^4]

- **Layer 1 (Core, 7 tools)**: `read`, `write`, `edit`, `exec`, `process`, `web_search`, `web_fetch` — marked as MVP or not[^4]
- **Layer 2 (Advanced, 13 tools)**: `browser`, `image`, `memory_search`, sessions, `message`, `cron`, etc.[^4]
- **Blocked tools (4)**: `nodes`, `canvas`, `llm_task`, `lobster` with reasons why[^4]
- **MVP Skills (3)**: `summarize`, `weather`, `healthcheck`[^4]
- **Post-MVP Skills (9)**: `github`, `obsidian`, `gog`, `session-logs`, etc.[^4]
- **Skipped Skills**: `1password` (too risky), social media (prefer manual), smart home (no devices)[^4]
- **Tool group shortcuts** for quick config references[^4]

### `docs/security.md` — Non-Negotiable Rules



Six rules you never break, borrowed from OpenClaw's security model:

1. **Shell command approval required** — `exec` always needs your confirmation before running[^4]
2. **Tool allow-list only** — anything not explicitly allowed is blocked by default[^3]
3. **Skill whitelist mode** — only explicitly listed skills are active (OpenClaw defaults to all-on, which is dangerous)[^4]
4. **Run in a restricted environment** — dedicated user account or UTM virtual machine for safety[^2]
5. **API key and cost limits** — keys only in `.env`, spending caps at both app and provider level[^6]
6. **Git safety** — never auto-commit or push

Also includes a threat model table and emergency procedures (how to kill the process, revert changes, review logs).

### `docs/costs-and-models.md` — Budget Planning



Follows OpenClaw's cost-optimization pattern of using cheap models for 90% of tasks and expensive models for complex reasoning:[^6][^5]

- **Default**: Claude 3.5 Haiku (~$0.25/M input) for simple tasks
- **Complex reasoning**: Claude Sonnet 4 (~$3/M input) for multi-step work
- **Free fallback**: Llama 3.3 via Ollama (runs locally on your M4, no API costs)[^5]
- **Monthly budget estimates**: $1–3 for light use, $3–8 for moderate, $8–25 for heavy
- **Budget controls**: daily and monthly caps in `config/agent.json` plus provider-level limits
- **Cost tracking table**: log your actual weekly spend to spot trends

### `TODO.md` — Your Task Backlog



Organized into four sections following the iterative slice approach:

- **🔴 Now**: Slice 1 (basic gateway shell — `npm start` → `/health` endpoint) and project scaffolding
- **🟡 Next**: Slices 2–4 (read/write/web tools, exec with approval, tool registry)
- **🔵 Later**: Agent loop, LLM router, skills, memory, web UI, model routing, sessions
- **✅ Done**: Documents created (today)

Each task is sized to fit one Cursor session (~30 minutes, 2–3 files).

### `docs/journal.md` — Build Log



Template with Session 1 already filled in. After each work session, ask Cursor:

> "Summarize what we built today in 5 bullets, list files touched, and note any open questions. Append to docs/journal.md."

This keeps you from getting lost after a few days away.[^1]

### `.env.example` — API Key Template



Lists every environment variable you'll need, with placeholder values and links to where to get each API key:
- Anthropic, OpenAI, OpenRouter
- Ollama (local, no key needed)
- Web search APIs (Brave, SerpAPI, Tavily)
- Server config (port, environment)
- Backup budget limits

### `config/agent.json` — Main Agent Config



The central configuration file, structured similarly to OpenClaw's `openclaw.json`:[^3][^6]
- Gateway settings (port 3000, localhost, local mode)
- Model routing (Haiku primary → Sonnet fallback → Ollama offline)
- Skill whitelist (summarize, weather, healthcheck)
- Memory and session storage paths
- Budget limits ($2/day, $25/month)
- Approval requirements (exec and message tools)

### `config/tools.json` — Tool Allow/Deny List



Starts conservative — only 6 core tools allowed:
- `read`, `write`, `edit`, `exec`, `web_search`, `web_fetch`

All 19 other tools are explicitly denied. As you build features and need more tools, move them from `deny` to `allow`. Includes tool group shortcuts for quick reference.[^4]

### `package.json` + `tsconfig.json` — Project Scaffolding



Ready-to-use Node.js + TypeScript project configuration:
- `npm run dev` starts the dev server with ts-node
- `npm run build` compiles TypeScript
- `npm start` runs the compiled output
- `npm test` runs Vitest
- Dependencies: Express, Anthropic SDK, OpenAI SDK, dotenv
- TypeScript strict mode enabled

### `.gitignore` — Git Safety



Prevents accidentally committing sensitive or unnecessary files: `.env` (API keys), `.miniclaw/` (runtime state), `node_modules/`, build output, OS files.

***

## How to Use These Files

### Step 1: Set Up Your Workspace

1. Download and unzip the starter kit
2. Open the `miniclaw/` folder in Cursor (File → Open Folder)
3. Copy `.env.example` to `.env` and add your Anthropic API key
4. Cursor will automatically read `.cursorrules` and know how to behave

### Step 2: Start Your First Slice

Open the Cursor chat and type:

> **"Plan"** — Read docs/requirements.md and TODO.md. Propose a very small next task that fits in 30 minutes and touches at most 2–3 files. Then wait.

Cursor will suggest scaffolding the Node/TS project (Slice 1 from TODO.md). When you approve:

> **"Do"** — Implement ONLY that next task. Show diffs, explain in simple language, and give me exact commands to run to test it.

After it's done:

> **"Review"** — Review the changes for bugs or missing pieces. Fix only those, then re-list test steps.

### Step 3: Log and Repeat

After each session, ask Cursor to update `docs/journal.md` and move completed tasks from "Now" to "Done" in `TODO.md`. Then pick the next slice.

### Naming Note

The project is currently named **MiniClaw**. If you prefer a different name (DeskClaw, VisionClaw, or anything else), do a find-and-replace across all files before starting — or just ask Cursor to rename it for you in the first session.

---

## References

1. [I am a non coder who like to engineer projects in cursor I have the ultra plan , I want to actually finish the projects that I start and not try to one shot them and basically ruin the project. Tell me how to set up my cursor , and give me essential documents I would need in order to start a complicated project. I am basically trying to make an open claw instance similar to the markdown project attached](https://www.perplexity.ai/search/35e505b3-3e1f-4ab5-828e-60251e738bf4) - You’ll get the most out of Cursor + OpenClaw-style projects if you treat them like real software pro...

2. [What Is OpenClaw? Complete Guide to the Open-Source AI Agent](https://milvus.io/blog/openclaw-formerly-clawdbot-moltbot-explained-a-complete-guide-to-the-autonomous-ai-agent.md) - Complete guide to OpenClaw (Clawdbot/Moltbot) — how it works, setup walkthrough, use cases, Moltbook...

3. [Configuration Reference - OpenClaw](https://docs.openclaw.ai/gateway/configuration-reference) - Config format is JSON5 (comments + trailing commas allowed). All fields are optional — OpenClaw uses...

4. [OpenClaw Setup Guide: 25 Tools + 53 Skills Explained | WenHao Yu](https://yu-wenhao.com/en/blog/openclaw-tools-skills-tutorial/) - Finished installing OpenClaw but unsure what to enable? This research-backed guide breaks down all 2...

5. [Free AI models for OpenClaw and how to configure them - LumaDock](https://lumadock.com/tutorials/free-ai-models-openclaw) - Learn how to configure OpenClaw with local models or free tiers, and set clean fallbacks without sur...

6. [OpenClaw Config Example (Sanitized) - gists · GitHub](https://gist.github.com/digitalknk/4169b59d01658e20002a093d544eb391) - This sanitized config shows the key settings referenced in the OpenClaw guide. Quick Start. Copy con...


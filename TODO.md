# TODO — MiniClaw Task Tracker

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

# Tools and Skills Reference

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

# MiniClaw — Local Agent Gateway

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

# Security Rules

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

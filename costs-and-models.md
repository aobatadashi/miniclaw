# Costs and Model Configuration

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

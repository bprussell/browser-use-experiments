# Browser-Use Experiments

A collection of compelling demonstrations of the [browser-use](https://github.com/browser-use/browser-use) library—an AI-powered browser automation tool.

## About Browser-Use

Browser-Use enables AI agents to autonomously navigate and interact with websites. Instead of writing brittle selectors and hardcoded automation scripts, you describe what you want in natural language, and the agent figures out how to do it.

## Experiments

### 1. Flight Deal Finder
**Location:** `flight-deal-finder/`

Automatically searches Google Flights for the cheapest flight options between two cities. Demonstrates:
- Real-time browser navigation
- Form filling and interaction
- Data extraction from dynamic content
- Task completion with natural language instructions

**Quick Start:**
```bash
cd flight-deal-finder
cp .env.example .env
# Edit .env with your API key
uv run main.py
```

See the [Flight Deal Finder README](flight-deal-finder/README.md) for full details.

---

### 2. Jira Service Desk Ticket Filler
**Location:** `jira-ticket-filler/`

Fills out a Jira service desk ticket using your **existing logged-in browser session**. Demonstrates:
- Connecting to an existing Chrome browser with saved login credentials
- Using your actual browser profile (cookies, sessions, etc.)
- Safe automation that stops before submitting (configurable)
- Intelligent form filling without hardcoded selectors

**Key Difference:** Uses YOUR browser with YOUR login—no additional authentication needed.

**Quick Start:**
```bash
cd jira-ticket-filler
# Close Chrome completely!
cp .env.example .env
# Edit .env with your API key and config.py with your Jira URL
uv run main.py
```

See the [Jira Ticket Filler README](jira-ticket-filler/README.md) for full details.

---

## Getting Started

### Prerequisites
- Python 3.11 or higher
- An API key from [OpenAI](https://platform.openai.com/api-keys) or [Anthropic](https://console.anthropic.com/)
- `uv` (recommended) - install via: `pip install uv`

### Running an Experiment

Each experiment is self-contained in its own directory:

```bash
cd <experiment-name>
cp .env.example .env
# Edit .env and add your API key
uv run main.py
```

---

## Why Browser-Use?

Traditional web automation is fragile:
- ❌ Requires brittle CSS selectors that break when UI changes
- ❌ Hardcoded logic for each website
- ❌ Breaks when layouts change

Browser-Use is intelligent:
- ✅ Describes intent in natural language
- ✅ AI understands page structure automatically
- ✅ Adapts to minor UI changes
- ✅ Works across different websites

---

## Resources

- **Browser-Use GitHub:** https://github.com/browser-use/browser-use
- **Browser-Use Docs:** https://docs.browser-use.com
- **OpenAI API:** https://platform.openai.com/docs
- **Anthropic API:** https://docs.anthropic.com

---

## Tips for Creating New Experiments

1. **Copy an existing experiment** as a template
2. **Keep it simple** - focus on one clear task
3. **Use natural language** - let the AI figure out the mechanics
4. **Test with both LLMs** - OpenAI and Anthropic behave differently
5. **Optimize for speed** - use `flash_mode=True` and `vision_detail_level='low'`

---

## Contributing

Found an interesting browser-use demo idea? Add it to the experiments!

---

## License

MIT License - see individual experiment directories for details.

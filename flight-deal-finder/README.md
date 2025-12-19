# Flight Deal Finder Demo

A compelling demonstration of the [browser-use](https://github.com/browser-use/browser-use) library. This app uses AI to automatically search Google Flights, extract flight data, and identify the best deals—all while you watch the browser navigate in real-time.

## Overview

Flight Deal Finder showcases:
- 🤖 **AI-Powered Automation**: Uses LLMs to understand and navigate websites
- 👀 **Real-Time Browsing**: Watch the browser interact with Google Flights live
- 📊 **Data Extraction**: Automatically extracts and formats flight information
- 💰 **Deal Identification**: Highlights the cheapest and best-value flight options

Perfect for a 5-minute demo at conferences, meetups, or presentations.

## Prerequisites

- Python 3.11 or higher
- `uv` package manager (install with `pip install uv` if needed)
- An API key from either:
  - **OpenAI** (for GPT-4) - get it at https://platform.openai.com/api-keys
  - **Anthropic** (for Claude) - get it at https://console.anthropic.com/
- Modern web browser (Chrome, Firefox, Safari, or Edge)

## Quick Start

### With `uv` (Recommended)

```bash
cd flight-deal-finder
cp .env.example .env
# Edit .env and add your API key
uv run main.py
```

That's it! `uv` handles virtual environment creation and dependency installation automatically.

### Alternative: Traditional pip Setup

```bash
cd flight-deal-finder
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# Edit .env and add your API key

python main.py
```

---

### Setup Configuration

1. **Copy the environment file**:
   ```bash
   cp .env.example .env
   ```

2. **Edit `.env` and add your API key** (one of these):
   ```
   OPENAI_API_KEY=sk-...
   # OR
   ANTHROPIC_API_KEY=sk-ant-...
   ```

3. **Run the demo**:
   - With `uv`: `uv run main.py`
   - With venv: `python main.py`

The browser will open and you'll see the AI searching for flights. Sit back and watch!

## Demo Flow (5-Minute Presentation)

### 0:00 - 0:30 | Introduction
Explain what you're about to show:
> "I'm going to demonstrate browser-use, a library that lets AI agents automatically navigate websites. Watch as it searches for flights from New York to Los Angeles using Google Flights."

### 0:30 - 1:00 | Show the Code
Walk through `main.py` briefly:
- Show how the task is defined
- Point out the LLM initialization
- Explain the agent setup

Key talking point:
> "The agent doesn't have hardcoded instructions on how to use Google Flights. Instead, we tell it what we want, and it figures out how to do it."

### 1:00 - 3:00 | Run the Demo
Execute `python main.py` and let it run:
- Point out when the browser opens
- Narrate what's happening: "Now it's navigating to Google Flights..."
- Highlight when it enters search parameters
- Draw attention to when results appear

Key talking points during execution:
- "Notice the browser is doing exactly what we'd do manually"
- "The AI understands the page layout and knows where to click"
- "It's extracting structured data from the search results"

### 3:00 - 4:30 | Review Results
Once complete, discuss the output:
- Show the formatted results table
- Highlight the best deal
- Explain what makes it valuable (price, duration, stops)

### 4:30 - 5:00 | Wrap Up
Discuss potential applications:
- "Imagine scaling this to monitor hundreds of routes daily"
- "Or extracting product information from multiple retailers"
- "Or automating form submissions with complex logic"

---

## Customization

### Change the Flight Route

Edit `config.py`:

```python
DEPARTURE_CITY = "San Francisco"
DEPARTURE_AIRPORT = "SFO"

ARRIVAL_CITY = "Miami"
ARRIVAL_AIRPORT = "MIA"
```

### Change Departure/Return Dates

```python
from datetime import datetime, timedelta

DEPARTURE_DATE = datetime(2024, 12, 25)  # Christmas travel
RETURN_DATE = datetime(2025, 1, 2)       # New Year return
```

### Change the LLM Provider

In `config.py`:

```python
LLM_PROVIDER = "anthropic"  # Use Claude instead of GPT-4
ANTHROPIC_MODEL = "claude-haiku-4-5"
```

### Run in Headless Mode

For faster execution (no visible browser):

```python
HEADLESS = True
```

---

## Architecture

```
main.py
├── display_header()           # Shows demo parameters
├── get_llm()                  # Initializes OpenAI or Anthropic
├── run_flight_search()        # Executes browser-use agent
└── display_sample_results()   # Shows formatted results

config.py
└── Demo configuration (airports, dates, LLM settings)
```

### How It Works

1. **Initialization**: The script initializes your chosen LLM (OpenAI or Anthropic)
2. **Task Definition**: A detailed task prompt tells the agent what to do
3. **Browser Automation**: The agent opens a browser, navigates to Google Flights, and performs the search
4. **Data Extraction**: Flight information is extracted from the search results
5. **Result Formatting**: Data is formatted into a beautiful CLI table
6. **Output**: Results are displayed with deal highlights

---

## Troubleshooting

### Getting Started with `uv`

If you see an error about `uv` not being found:

**Solution**:
```bash
# Install uv (once, globally)
pip install uv

# Then run:
uv run main.py
```

Or just use the traditional pip approach instead (Option 2 in Quick Start).

### "OPENAI_API_KEY not set"

**Problem**: You forgot to add your API key to `.env`

**Solution**:
```bash
cp .env.example .env
# Edit .env and add: OPENAI_API_KEY=sk-...
```

### "Module browser_use not found"

**Problem**: Dependencies aren't installed

**Solution** (choose one):
```bash
# If using uv:
uv sync

# If using pip:
pip install -r requirements.txt
```

### "Browser doesn't open"

**Problem**: Chrome/Chromium not installed or Playwright needs setup

**Solution**:
```bash
playwright install chromium
```

### "Agent times out or gets stuck"

**Problem**: Google Flights page is slow to load or structure changed

**Solution**:
- Increase `TIMEOUT_SECONDS` in `config.py`
- Check if Google Flights UI has changed
- Try running without other browser windows open

### "Results look incomplete"

**Problem**: Google Flights may have blocked the request or page structure changed

**Solution**:
- Run again (sometimes Google Flights loads differently)
- Check if browser-use library has updates: `uv pip install --upgrade browser-use`
- Consider switching to a different flight API

---

## Production Considerations

For deploying Flight Deal Finder in production:

1. **API Costs**: OpenAI API calls cost ~$0.01-0.05 per search
2. **Rate Limiting**: Google Flights may block rapid requests; add delays between searches
3. **Error Handling**: Implement robust retry logic for failed searches
4. **Data Validation**: Verify extracted flight data before storing
5. **Caching**: Cache results to avoid redundant searches
6. **Monitoring**: Track success rates and execution times
7. **Proxy Rotation**: Use proxies to avoid IP-based blocking

---

## Resources

- **browser-use GitHub**: https://github.com/browser-use/browser-use
- **browser-use Docs**: https://browser-use.com
- **OpenAI API Docs**: https://platform.openai.com/docs
- **Anthropic API Docs**: https://docs.anthropic.com
- **Playwright Docs**: https://playwright.dev

---

## License

This demo is provided as-is for educational purposes.

---

## Questions?

For issues or questions about browser-use itself, visit:
https://github.com/browser-use/browser-use/issues

For questions about this demo, feel free to customize it or reach out!

Happy demoing! 🚀

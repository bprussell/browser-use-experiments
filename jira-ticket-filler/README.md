# Jira Service Desk Ticket Filler

Demonstrates browser-use with an **existing logged-in browser session**. The agent fills out a Jira service desk ticket using your saved login credentials—no manual authentication required.

Perfect for automating repetitive ticket creation while you stay logged in to your account.

## Key Features

- 🔑 **Uses Your Existing Browser** - Leverages saved cookies and login sessions
- 🤖 **Natural Language** - Just describe what ticket to create
- ✋ **Safe by Default** - Stops before submitting (configurable)
- 📋 **Form Intelligence** - Finds and fills form fields automatically
- 🔍 **Real Browser** - Uses your actual Chrome profile, not a headless instance

## Prerequisites

- Python 3.11 or higher
- `uv` package manager (install with `pip install uv` if needed)
- One of these Chromium-based browsers (with your Jira login already saved):
  - **Google Chrome** (recommended for most users)
  - **Microsoft Edge** (recommended if you need to keep Chrome open)
  - Other Chromium-based browsers
- An API key from either:
  - **OpenAI** (for GPT-4) - get it at https://platform.openai.com/api-keys
  - **Anthropic** (for Claude) - get it at https://console.anthropic.com/
- **Important:** The browser you choose must be completely closed before running (see below)

## Setup

### 1. Log In to Jira in Your Browser (REQUIRED!)

**This is critical!** The demo uses your browser's saved login cookies. You must manually log in first.

**Step-by-step:**
1. Open your chosen browser (Edge or Chrome)
2. Navigate to your Jira portal (e.g., `https://e-gineering.atlassian.net/servicedesk/customer/portals`)
3. **Log in with your credentials** and make sure you see the service desk
4. **IMPORTANT: Close the browser completely** (not just minimize)
5. Wait a moment for the profile to save

When you run the script, browser-use will launch the browser and use the saved login cookies from your profile. The agent will already be authenticated without needing to log in again.

### 2. Install Dependencies with `uv`

```bash
cd jira-ticket-filler
uv sync
```

`uv` handles virtual environment creation and dependency installation automatically.

**Alternative (if you prefer pip):**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Choose Your Browser

Edit `config.py` and set `BROWSER_TYPE`:

```python
# Option 1: Use Microsoft Edge (if you need to keep Chrome open)
BROWSER_TYPE = "edge"

# Option 2: Use Google Chrome
BROWSER_TYPE = "chrome"
```

**Recommendation for Presentations:** Use Edge if you're presenting in Chrome. This way you can keep your presentation open in Chrome while the automation runs in Edge.

### 3. Configure Your Browser Path

Edit `config.py` and verify the paths match your system:

**Windows:**
```python
CHROME_EXECUTABLE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
CHROME_USER_DATA_DIR = os.path.expanduser(r"%LOCALAPPDATA%\Google\Chrome\User Data")
```

**macOS:**
```python
CHROME_EXECUTABLE = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CHROME_USER_DATA_DIR = os.path.expanduser("~/Library/Application Support/Google/Chrome")
```

**Linux:**
```python
CHROME_EXECUTABLE = "/usr/bin/google-chrome"
CHROME_USER_DATA_DIR = os.path.expanduser("~/.config/google-chrome")
```

### 4. Set Up API Key

```bash
cp .env.example .env
# Edit .env and add your API key
```

### 5. Configure Jira Portal (if needed)

Edit `config.py`:
```python
JIRA_PORTAL_URL = "https://your-company.atlassian.net/servicedesk/customer/portals"
```

(Already set to `https://e-gineering.atlassian.net/servicedesk/customer/portals`)

### 6. Run the Demo

```bash
python main.py
```

Or with `uv`:
```bash
uv run main.py
```

## Important: Close the Right Browser

**Critical:** You MUST completely close the browser you selected before running this script.

Why? Browsers lock profile access while running. If your selected browser is open, browser-use cannot connect to your profile.

**If using Edge:**
```bash
# Make sure Edge is fully closed, then:
python main.py
# Chrome can stay open for your presentation!
```

**If using Chrome:**
```bash
# Make sure Chrome is fully closed, then:
python main.py
```

The script will remind you before starting which browser needs to be closed.

## How It Works

1. **Connects to your browser profile** - Uses your saved login cookies and session data
2. **Navigates to Jira portal** - Opens your service desk
3. **Fills out the ticket form** - Uses AI to understand and complete the form
4. **Stops before submitting** - By default, doesn't click submit (configurable)
5. **Shows you the result** - You can review and submit manually if satisfied

## Configuration

Edit `config.py` to customize:

### Ticket Details
```python
TICKET_ISSUE = "Your issue title"
TICKET_DESCRIPTION = "Your detailed description"
```

### Stop Before Submit
```python
STOP_BEFORE_SUBMIT = True  # Don't submit automatically
STOP_BEFORE_SUBMIT = False # Auto-submit the ticket
```

### LLM Provider
```python
LLM_PROVIDER = "anthropic"  # or "openai"
ANTHROPIC_MODEL = "claude-sonnet-4-5"
OPENAI_MODEL = "gpt-4"
```

## Troubleshooting

### "Browser opened but I'm not logged in"

**Problem:** The browser profile doesn't have saved login cookies for Jira

**Solution:**
1. Close the browser completely
2. Open the browser again (the same one you configured)
3. Go to your Jira portal
4. Log in with your credentials
5. Wait a moment for the page to fully load
6. Close the browser **completely** (not just minimize)
7. Run the script again

The saved cookies are only available when you close the browser, so make sure step 6 is complete!

### "Browser is already running" or "Profile locked"

**Problem:** Your selected browser is still open

**Solution:**
1. Close the browser (Edge or Chrome) completely (check task manager)
2. Wait a moment for the lock to release
3. Run the script again

### "Browser executable not found"

**Problem:** Your browser's executable path is wrong

**Solution:**
1. Check your browser installation path on your system
2. Update the correct `*_EXECUTABLE` variable in `config.py`
3. On Windows, use raw strings: `r"C:\Program Files\Google\Chrome\Application\chrome.exe"`

### "User data directory not found"

**Problem:** Your browser's user data directory path is incorrect

**Solution:**
1. Verify the path exists on your system
2. Use absolute paths, not relative paths
3. On Windows, use `os.path.expanduser()` or raw strings with the correct path for your chosen browser

### Import errors with browser_use

**Problem:** Dependencies not installed

**Solution:**
```bash
# With uv (recommended):
uv sync

# Or with pip:
pip install -r requirements.txt
```

## Example Usage

### Default (Fill Form, Stop Before Submit)

```bash
python main.py
# Agent fills out the form and waits for your review
# You can then manually submit or modify before submitting
```

### Auto-Submit

Edit `config.py`:
```python
STOP_BEFORE_SUBMIT = False
```

Then:
```bash
python main.py
# Agent fills out and submits the ticket
```

## Advanced: Using Your Own Browser Profile Path

If you use Chrome profiles besides "Default", check Chrome's user data directory:

**Windows:**
```
%LOCALAPPDATA%\Google\Chrome\User Data\
```

You'll see folders like "Default", "Profile 1", "Profile 2", etc. Use the one you want:

```python
CHROME_PROFILE = "Profile 1"
```

## Security Notes

- ✅ Your login credentials stay in Chrome—the script only uses your saved session
- ✅ The script runs on your machine, not a remote server
- ✅ API keys are stored locally in `.env` (don't commit this!)
- ✅ By default, the script stops before submitting (safe for testing)

## Next Steps

- Modify `TICKET_ISSUE` and `TICKET_DESCRIPTION` to test different tickets
- Change `LLM_PROVIDER` to try OpenAI vs Anthropic
- Set `STOP_BEFORE_SUBMIT = False` once you're confident
- Add error handling for specific Jira workflows

## Resources

- **Browser-Use Docs:** https://docs.browser-use.com
- **Jira API:** https://developer.atlassian.com/cloud/jira/rest/v3/
- **OpenAI API:** https://platform.openai.com/docs
- **Anthropic API:** https://docs.anthropic.com

---

## Tips for Success

1. **Test with STOP_BEFORE_SUBMIT = True first** - Review the filled form before submitting
2. **Keep browser closed** - Chrome must be fully closed before running
3. **Use flash_mode** - Already enabled for speed
4. **Descriptive issue text** - The better your TICKET_DESCRIPTION, the better the AI fills the form
5. **Same Jira instance** - Works best on the Jira instance where you're already logged in

Happy automating! 🚀

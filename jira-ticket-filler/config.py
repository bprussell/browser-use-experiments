"""
Configuration for Jira Service Desk Ticket Filler
"""
import os
from pathlib import Path

# Jira Service Desk Configuration
JIRA_PORTAL_URL = "http://servicedesk.e-gineering.com"

# Browser Configuration - Using Existing Browser
# Choose between "chrome" or "edge"
# Use "edge" if you need to keep Chrome open (e.g., for presentations)
BROWSER_TYPE = "edge"  # Change to "chrome" if you prefer Chrome

# Windows Chrome paths
CHROME_EXECUTABLE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
CHROME_USER_DATA_DIR = os.path.expanduser(r"%LOCALAPPDATA%\Google\Chrome\User Data")
CHROME_PROFILE = "Default"

# Windows Edge paths
# Make sure to log into Jira in Edge, then CLOSE Edge before running this script
# The cookies will be saved in the profile directory
EDGE_EXECUTABLE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
EDGE_USER_DATA_DIR = os.path.expanduser(r"%LOCALAPPDATA%\Microsoft\Edge\User Data")
EDGE_PROFILE = "Default"  # Change to "Profile 1", "Profile 2", etc. if using a different profile

# LLM Configuration
LLM_PROVIDER = "anthropic"  # Use one of: "openai" or "anthropic"
OPENAI_MODEL = "gpt-4"
ANTHROPIC_MODEL = "claude-sonnet-4-5"

# Ticket Details (will be filled with AI)
TICKET_ISSUE = "Test ticket from browser-use automation"
TICKET_DESCRIPTION = "This is a test service desk ticket created by a browser-use agent. The agent filled out this form automatically without human intervention."

# Stop Before Submitting
STOP_BEFORE_SUBMIT = True  # If True, agent will not click the submit button

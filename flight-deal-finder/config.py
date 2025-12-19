"""
Configuration for Flight Deal Finder Demo
"""
from datetime import datetime, timedelta

# Demo flight parameters - customize these for different demonstrations
DEPARTURE_CITY = "Indianapolis"
DEPARTURE_AIRPORT = "IND"

ARRIVAL_CITY = "Cancun"
ARRIVAL_AIRPORT = "CUN"

# Calculate dates dynamically
TODAY = datetime.now()
DEPARTURE_DATE = TODAY + timedelta(days=7)  # 7 days from now
RETURN_DATE = TODAY + timedelta(days=10)    # 10 days from now

# Format for display
DEPARTURE_DATE_STR = DEPARTURE_DATE.strftime("%a, %b %d")
RETURN_DATE_STR = RETURN_DATE.strftime("%a, %b %d")

# Flight search parameters
PASSENGERS = 1
CABIN_CLASS = "economy"

# Browser configuration
HEADLESS = False  # Set to True to run without visible browser
TIMEOUT_SECONDS = 60

# LLM Configuration
# Use one of: "openai" or "anthropic"
LLM_PROVIDER = "anthropic"  # Using Anthropic/Claude

# OpenAI settings
OPENAI_MODEL = "gpt-4"

# Anthropic settings
# Use one of these models (check https://console.anthropic.com/ for available models)
ANTHROPIC_MODEL = "claude-sonnet-4-5"

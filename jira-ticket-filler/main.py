#!/usr/bin/env python3
"""
Jira Service Desk Ticket Filler
Demonstrates using browser-use with an existing logged-in browser session
"""

import os
import sys
import asyncio
from pathlib import Path
from textwrap import dedent
from dotenv import load_dotenv
from config import (
    JIRA_PORTAL_URL,
    BROWSER_TYPE,
    CHROME_EXECUTABLE,
    CHROME_USER_DATA_DIR,
    CHROME_PROFILE,
    EDGE_EXECUTABLE,
    EDGE_USER_DATA_DIR,
    EDGE_PROFILE,
    TICKET_ISSUE,
    TICKET_DESCRIPTION,
    STOP_BEFORE_SUBMIT,
    LLM_PROVIDER,
    OPENAI_MODEL,
    ANTHROPIC_MODEL,
)

# Load API keys from .env file
load_dotenv()


def get_llm():
    """Initialize LLM provider (OpenAI or Anthropic)."""
    from browser_use import ChatOpenAI, ChatAnthropic

    if LLM_PROVIDER.lower() == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("Error: OPENAI_API_KEY not set in .env file")
            sys.exit(1)
        return ChatOpenAI(model=OPENAI_MODEL)

    elif LLM_PROVIDER.lower() == "anthropic":
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            print("Error: ANTHROPIC_API_KEY not set in .env file")
            sys.exit(1)
        return ChatAnthropic(model=ANTHROPIC_MODEL)

    else:
        print(f"Error: Unknown LLM provider '{LLM_PROVIDER}'")
        sys.exit(1)


async def fill_jira_ticket():
    """
    Use browser-use to fill out a Jira service desk ticket.

    Uses an existing Chrome browser with saved login credentials.
    """
    from browser_use import Agent, Browser

    print("\n" + "=" * 60)
    print("🎫 Jira Service Desk Ticket Filler")
    print("=" * 60)

    # Select browser
    if BROWSER_TYPE.lower() == "edge":
        print(f"\n📱 Using Microsoft Edge")
        executable = EDGE_EXECUTABLE
        user_data = EDGE_USER_DATA_DIR
        profile = EDGE_PROFILE
    else:
        print(f"\n📱 Using Google Chrome")
        executable = CHROME_EXECUTABLE
        user_data = CHROME_USER_DATA_DIR
        profile = CHROME_PROFILE

    # Important reminder
    print(f"\n⚠️  IMPORTANT: Make sure {BROWSER_TYPE.capitalize()} is completely closed!")
    print("   The browser must not be running to use existing profile.\n")

    response = input("Press Enter to continue (or Ctrl+C to cancel)...")

    # 1. Initialize the LLM
    llm = get_llm()
    print(f"✓ LLM initialized: {LLM_PROVIDER}")

    # 2. Create a Browser instance connected to existing browser
    print(f"\n📱 Connecting to existing {BROWSER_TYPE.capitalize()} browser...")
    print(f"   Profile: {profile}")
    print(f"   Location: {user_data}")

    browser = Browser(
        # Point to existing browser installation
        executable_path=executable,
        # Point to browser's user data directory (contains login cookies, etc.)
        user_data_dir=user_data,
        # Specify which profile to use
        profile_directory=profile,
    )

    # 3. Define the task
    stop_instruction = (
        "STOP BEFORE CLICKING IT - just show me the filled form"
        if STOP_BEFORE_SUBMIT
        else "submit the ticket"
    )

    task = dedent(f"""
        Navigate to {JIRA_PORTAL_URL} and fill out a new service desk ticket.

        Issue/Summary: {TICKET_ISSUE}
        Description: {TICKET_DESCRIPTION}

        Fill out all required fields with this information.
        Look for the "Create Issue" or similar button but {stop_instruction}.
    """).strip()

    print(f"\n🎯 Task: Fill out Jira service desk ticket")
    print(f"   Issue: {TICKET_ISSUE}")

    # 4. Create the agent
    agent = Agent(
        task=task,
        llm=llm,
        browser=browser,  # Use the existing browser instance
        flash_mode=True,
        vision_detail_level='low',
    )

    # 5. Run the agent
    print("\n🚀 Starting ticket filler...\n")
    result = await agent.run()

    # 6. Close the browser
    print("\n✓ Closing browser...")
    await browser.close()

    return result


async def main():
    """Main entry point."""
    try:
        result = await fill_jira_ticket()

        if result:
            print("\n✅ Ticket Form Complete!")
            print("=" * 60)
            print(result)
            if STOP_BEFORE_SUBMIT:
                print("\n⚠️  Form filled but NOT submitted (as configured).")
                print("   You can now review and submit manually if desired.")
        else:
            print("\n⚠️ No results returned")

    except KeyboardInterrupt:
        print("\n\n⏹️ Demo interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())

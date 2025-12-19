#!/usr/bin/env python3
"""
Flight Deal Finder Demo
Demonstrates browser-use library for automated web tasks
"""

import os
import sys
import asyncio
from dotenv import load_dotenv
from config import (
    DEPARTURE_CITY,
    DEPARTURE_AIRPORT,
    ARRIVAL_CITY,
    ARRIVAL_AIRPORT,
    DEPARTURE_DATE_STR,
    RETURN_DATE_STR,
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


async def search_flights():
    """
    Use browser-use to search Google Flights.

    This is the core of the demo - a simple, straightforward use of the Agent API.
    """
    from browser_use import Agent

    # 1. Initialize the LLM
    llm = get_llm()
    print(f"✓ LLM initialized: {LLM_PROVIDER}")

    # 2. Define the task - simple, natural language instructions
    task = f"""Go to Google Flights and search for flights:
- From: {DEPARTURE_CITY} ({DEPARTURE_AIRPORT})
- To: {ARRIVAL_CITY} ({ARRIVAL_AIRPORT})
- Departure: {DEPARTURE_DATE_STR}
- Return: {RETURN_DATE_STR}

Find and show me the cheapest 3 flight options with their prices and times."""

    print(f"\n🎯 Task: Search flights {DEPARTURE_AIRPORT} → {ARRIVAL_AIRPORT}")
    print(f"📅 Dates: {DEPARTURE_DATE_STR} to {RETURN_DATE_STR}\n")

    # 3. Create the agent with optimizations
    agent = Agent(
        task=task,
        llm=llm,
        flash_mode=True,  # Fast mode - skip evaluation/thinking
        vision_detail_level='low',  # Lower resolution for speed
    )

    # 5. Run the agent - it will now:
    #    - Open the browser
    #    - Navigate to Google Flights
    #    - Fill in the search form
    #    - Click buttons and interact with the page
    #    - Extract the flight information
    print("🚀 Starting browser automation...\n")
    result = await agent.run()

    return result


async def main():
    """Main entry point."""
    try:
        result = await search_flights()

        # Display the results from the agent
        if result:
            print("\n✅ Flight Search Complete!")
            print("=" * 60)
            print(result)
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

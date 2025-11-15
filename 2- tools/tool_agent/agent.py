from google.adk.agents import Agent
from google.adk.tools import google_search   
from datetime import datetime

def get_current_time() -> dict:
    """Get the current time in the format YYYY-MM-DD HH:MM:SS"""
    return {
        "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

root_agent = Agent(
    name="Tool_agent",
    model="gemini-2.0-flash",
    description="Tool agent",
    instruction=""" You are a helpful assistant that can use the following tools:
                - google_search
                   
    """,
   
    tools=[google_search], 
    # tools=[get_current_time], # - get_current_time
    # tools=[google_search, get_current_time], # <--- Doesn't work
    max_output_tokens=512,
)

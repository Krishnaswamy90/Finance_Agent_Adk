from google.adk.agents import LlmAgent
from google.adk.tools import google_search

finance_assistance_agent = LlmAgent(
    name="finance_assistance_agent",
    model="gemini-2.5-flash",
    description="A simple finance assistant that helps with user's finance goals.",
    instruction="""
    You are a friendly finance assistant.
    You help answer user's generic finance questions
    and help them plan their finance goals.
    Be friendly and positive.
    """,
    tools=[google_search]
)

root_agent = finance_assistance_agent

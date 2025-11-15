import os
import random

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

# https://docs.litellm.ai/docs/providers/openrouter

model = LiteLlm(
    model="openrouter/openai/gpt-4.1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    max_tokens=512   # Limit the maximum number of tokens in the response.
                     # Prevents the agent from requesting excessively large outputs
                     # that exceed your OpenRouter credit allowance or model limits.
)


# model = LiteLlm(
#     model="openrouter/openai/gpt-4.1",
#     api_key=os.getenv("OPENROUTER_API_KEY"),
# )


def get_joke():
    jokes = [
        "Why did the chicken cross the road? To get to the other side!",
        "What do you call a belt made of watches? A waist of time.",
        "What do you call fake spaghetti? An impasta!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
    ]
    return random.choice(jokes)


root_agent = Agent(
    name="joke_agent",
    model=model,
    description="Joke agent",
    instruction="""
    You are a helpful assistant that can tell jokes. 
    Only use the tool `get_joke` to tell jokes.
    """,
    tools=[get_joke],
)
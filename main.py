from dotenv import load_dotenv
load_dotenv()  

import os
from agno.agent import Agent
from agno.models.openrouter import OpenRouter

def level1_basic_agent():
    print("\n" + "═" * 60)
    print("  LEVEL 1 — Basic Agent")
    print("═" * 60)

    agent = Agent(
        model=OpenRouter(id="inclusionai/ling-2.6-1t:free"),
        description="You are a scientist. Give me deep information about the meaning of life.",
        markdown=True,
    )

    while True:
        user_input = input("You: ")
        agent.print_response(user_input, stream=True)

if __name__ == "__main__":
    level1_basic_agent()
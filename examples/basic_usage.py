#!/usr/bin/env python3
"""
Basic example of using the software agents system.

This script demonstrates how to create a coordinator agent and a development agent,
then use them to generate and explain code.
"""
import asyncio
import os
from dotenv import load_dotenv

from software_agents.agents.development_agent import DevelopmentAgent
from software_agents.agents.coordinator import CoordinatorAgent
from software_agents.agents.base import AgentMessage

# Load environment variables
load_dotenv()


async def main():
    # Create agents
    coordinator = CoordinatorAgent()
    
    dev_agent = DevelopmentAgent(
        agent_id="dev_agent_1",
        name="Senior Developer",
        description="A senior software developer agent"
    )
    
    # Register agents with the coordinator
    coordinator.register_agent(dev_agent)
    
    print("=== Registered Agents ===")
    for agent in coordinator.get_agent_info():
        print(f"- {agent['name']} ({agent['agent_id']}): {agent['description']}")
    print()
    
    # Example 1: Generate code
    print("=== Example 1: Generating Code ===")
    code_gen_msg = AgentMessage(
        sender="user",
        recipient="dev_agent_1",
        content={
            "task_type": "generate_code",
            "requirements": "A Python function that calculates the nth Fibonacci number using dynamic programming",
            "language": "python"
        }
    )
    
    response = await coordinator.process_message(code_gen_msg)
    if response.success:
        print("Code generated successfully!")
        code_snippet = response.content["code_snippets"][0]
        print(f"\nGenerated code (language: {code_snippet['language']}):")
        print(code_snippet['code'])
    else:
        print(f"Error generating code: {response.content}")
    
    print("\n" + "="*50 + "\n")
    
    # Example 2: Explain code
    print("=== Example 2: Explaining Code ===")
    code_to_explain = """
def fibonacci(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n+1):
        a, b = b, a + b
    return b
    """
    
    explain_msg = AgentMessage(
        sender="user",
        recipient="dev_agent_1",
        content={
            "task_type": "explain_code",
            "code": code_to_explain
        }
    )
    
    response = await coordinator.process_message(explain_msg)
    if response.success:
        print("Code explanation:")
        print(response.content["explanation"])
    else:
        print(f"Error explaining code: {response.content}")


if __name__ == "__main__":
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("Error: ANTHROPIC_API_KEY environment variable not set.")
        print("Please set it with your Claude API key.")
    else:
        asyncio.run(main())


"""
Simple chat example using MCPAgent with built-in conversation memory.

This example demonstrates how to use MCPAgent with its built-in
conversation history capabilities for contextual interactions.
"""

import asyncio
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from mcp_use import MCPAgent, MCPClient


async def run_memory_chat():
    # Load environment variables
    load_dotenv()

    # Create MCP client from configuration
    client = MCPClient.from_config_file(
        os.path.join(
            os.path.dirname(__file__),
            "browser_mcp.json"
        )
    )

    # Initialize Groq LLM
    llm = ChatGroq(model="qwen/qwen3-32b")

    # Create MCP agent with conversation memory
    agent = MCPAgent(
        llm=llm,
        client=client,
        max_steps=15,
        memory_enabled=True
    )

    print("Initializing MCP Chatbot...")
    print("Type 'clear' to clear memory.")
    print("Type 'exit' to quit.")

    try:
        while True:
            user_input = input("\nEnter your message: ")

            if user_input.lower() in ["exit", "quit", "bye"]:
                print("Exiting chat")
                break

            if user_input.lower() == "clear":
                agent.clear_conversation_history()
                print("Conversation history cleared")
                continue

            try:
                print("\nChatbot: ", end="", flush=True)

                result = await agent.run(user_input)

                print(f"\nResult: {result}")

            except Exception as e:
                print(f"Error: {e}")

    finally:
        if client and client.sessions:
            await client.close_all_sessions()


if __name__ == "__main__":
    asyncio.run(run_memory_chat())

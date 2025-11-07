"""
Mini AI Agent - Core Logic

This agent can:
1. Receive a task from the user
2. Decide which tools to use
3. Execute tools
4. Respond with results
"""

import os
import json
from typing import List, Dict, Any
from dotenv import load_dotenv

# Import our tools
from tools import TOOL_SCHEMAS, execute_tool

# Load environment variables from .env file
load_dotenv()


class MiniAgent:
    """
    A simple AI agent that can use tools to complete tasks.
    """

    def __init__(self, api_provider: str = "openai"):
        """
        Initialize the agent.

        Args:
            api_provider: "openai" or "anthropic"
        """
        self.api_provider = api_provider
        self.conversation_history = []

        # Initialize the appropriate AI client
        if api_provider == "openai":
            try:
                from openai import OpenAI
                api_key = os.getenv("OPENAI_API_KEY")
                if not api_key:
                    raise ValueError("OPENAI_API_KEY not found in .env file")
                self.client = OpenAI(api_key=api_key)
                self.model = "gpt-4o-mini"  # Cheaper and faster model
                print("✓ Using OpenAI API")
            except ImportError:
                raise ImportError("OpenAI package not installed. Run: pip install openai")

        elif api_provider == "anthropic":
            try:
                from anthropic import Anthropic
                api_key = os.getenv("ANTHROPIC_API_KEY")
                if not api_key:
                    raise ValueError("ANTHROPIC_API_KEY not found in .env file")
                self.client = Anthropic(api_key=api_key)
                self.model = "claude-3-5-sonnet-20241022"
                print("✓ Using Anthropic Claude API")
            except ImportError:
                raise ImportError("Anthropic package not installed. Run: pip install anthropic")

        else:
            raise ValueError(f"Unknown API provider: {api_provider}")

    def run(self, user_message: str, verbose: bool = True) -> str:
        """
        Run the agent with a user message.

        Args:
            user_message: The task or question from the user
            verbose: Whether to print detailed logs

        Returns:
            The agent's final response
        """
        if verbose:
            print(f"\n{'='*60}")
            print(f"USER: {user_message}")
            print(f"{'='*60}\n")

        # Add user message to conversation
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        # Run the agent loop (max 10 iterations to prevent infinite loops)
        for iteration in range(10):
            if verbose:
                print(f"[Agent Iteration {iteration + 1}]")

            # Get response from AI
            response = self._get_ai_response()

            # Check if AI wants to use tools
            if self.api_provider == "openai":
                tool_calls = response.choices[0].message.tool_calls

                if tool_calls:
                    # AI wants to use tools
                    if verbose:
                        print(f"  → Agent is using {len(tool_calls)} tool(s)")

                    # Add assistant message to history
                    self.conversation_history.append({
                        "role": "assistant",
                        "content": response.choices[0].message.content,
                        "tool_calls": [
                            {
                                "id": tc.id,
                                "type": "function",
                                "function": {
                                    "name": tc.function.name,
                                    "arguments": tc.function.arguments
                                }
                            }
                            for tc in tool_calls
                        ]
                    })

                    # Execute each tool
                    for tool_call in tool_calls:
                        tool_name = tool_call.function.name
                        tool_args = json.loads(tool_call.function.arguments)

                        if verbose:
                            print(f"    • Calling tool: {tool_name}")
                            print(f"      Arguments: {tool_args}")

                        # Execute the tool
                        result = execute_tool(tool_name, tool_args)

                        if verbose:
                            print(f"      Result: {result}")

                        # Add tool result to conversation
                        self.conversation_history.append({
                            "role": "tool",
                            "tool_call_id": tool_call.id,
                            "content": result
                        })

                    # Continue loop to get next AI response
                    continue

                else:
                    # AI is done, return final response
                    final_response = response.choices[0].message.content
                    self.conversation_history.append({
                        "role": "assistant",
                        "content": final_response
                    })

                    if verbose:
                        print(f"\n{'='*60}")
                        print(f"AGENT: {final_response}")
                        print(f"{'='*60}\n")

                    return final_response

            elif self.api_provider == "anthropic":
                # Handle Anthropic's response format
                if response.stop_reason == "tool_use":
                    # AI wants to use tools
                    tool_uses = [block for block in response.content if block.type == "tool_use"]

                    if verbose:
                        print(f"  → Agent is using {len(tool_uses)} tool(s)")

                    # Add assistant message to history
                    self.conversation_history.append({
                        "role": "assistant",
                        "content": response.content
                    })

                    # Execute each tool
                    tool_results = []
                    for tool_use in tool_uses:
                        tool_name = tool_use.name
                        tool_args = tool_use.input

                        if verbose:
                            print(f"    • Calling tool: {tool_name}")
                            print(f"      Arguments: {tool_args}")

                        # Execute the tool
                        result = execute_tool(tool_name, tool_args)

                        if verbose:
                            print(f"      Result: {result}")

                        tool_results.append({
                            "type": "tool_result",
                            "tool_use_id": tool_use.id,
                            "content": result
                        })

                    # Add tool results to conversation
                    self.conversation_history.append({
                        "role": "user",
                        "content": tool_results
                    })

                    # Continue loop to get next AI response
                    continue

                else:
                    # AI is done, return final response
                    final_text = ""
                    for block in response.content:
                        if hasattr(block, "text"):
                            final_text += block.text

                    self.conversation_history.append({
                        "role": "assistant",
                        "content": response.content
                    })

                    if verbose:
                        print(f"\n{'='*60}")
                        print(f"AGENT: {final_text}")
                        print(f"{'='*60}\n")

                    return final_text

        return "Agent reached maximum iterations"

    def _get_ai_response(self):
        """
        Get a response from the AI model.

        Returns:
            AI response object
        """
        if self.api_provider == "openai":
            return self.client.chat.completions.create(
                model=self.model,
                messages=self.conversation_history,
                tools=TOOL_SCHEMAS,
                tool_choice="auto"
            )

        elif self.api_provider == "anthropic":
            # Convert tool schemas to Anthropic format
            anthropic_tools = []
            for schema in TOOL_SCHEMAS:
                anthropic_tools.append({
                    "name": schema["function"]["name"],
                    "description": schema["function"]["description"],
                    "input_schema": schema["function"]["parameters"]
                })

            # Convert conversation history to Anthropic format
            messages = []
            for msg in self.conversation_history:
                if msg["role"] in ["user", "assistant"]:
                    messages.append({
                        "role": msg["role"],
                        "content": msg["content"]
                    })

            return self.client.messages.create(
                model=self.model,
                max_tokens=4096,
                messages=messages,
                tools=anthropic_tools
            )

    def reset(self):
        """Reset the conversation history."""
        self.conversation_history = []


# ============================================================================
# SIMPLE USAGE EXAMPLE
# ============================================================================

if __name__ == "__main__":
    # This runs if you execute: python agent.py

    print("\n🤖 Mini AI Agent - Simple Test\n")

    try:
        # Create agent (will use OpenAI by default)
        agent = MiniAgent(api_provider="openai")

        # Run a simple test
        response = agent.run("What is 15 multiplied by 23?")

        print("\n✓ Agent test completed successfully!")

    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure you have:")
        print("1. Created a .env file with your API key")
        print("2. Installed requirements: pip install -r requirements.txt")

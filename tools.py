"""
Tools that the AI agent can use.

Each tool is a Python function that the agent can call to perform actions.
"""

import json
import random
from datetime import datetime


# ============================================================================
# TOOL DEFINITIONS
# ============================================================================

def calculate(expression: str) -> str:
    """
    Calculate a mathematical expression.

    Args:
        expression: A math expression like "2 + 2" or "10 * 5"

    Returns:
        The result of the calculation
    """
    try:
        # Safe evaluation of math expressions
        result = eval(expression, {"__builtins__": {}}, {})
        return f"Result: {result}"
    except Exception as e:
        return f"Error calculating: {str(e)}"


def search_information(query: str) -> str:
    """
    Search for information (simulated for demo).

    In a real agent, this would call a real search API.
    For demo purposes, it returns simulated results.

    Args:
        query: What to search for

    Returns:
        Search results
    """
    # Simulated search results for demo
    mock_results = {
        "weather": "Current weather: Sunny, 72°F (22°C)",
        "python": "Python is a high-level programming language known for readability and versatility.",
        "ai": "Artificial Intelligence (AI) refers to systems that can perform tasks requiring human intelligence.",
        "agent": "An AI agent is an autonomous system that can perceive, reason, and act to achieve goals.",
    }

    # Find relevant result
    for key, value in mock_results.items():
        if key in query.lower():
            return f"Search results for '{query}':\n{value}"

    return f"Search results for '{query}':\nFound general information about your query."


def write_file(filename: str, content: str) -> str:
    """
    Write content to a file.

    Args:
        filename: Name of the file to create
        content: Content to write to the file

    Returns:
        Success or error message
    """
    try:
        with open(filename, 'w') as f:
            f.write(content)
        return f"Successfully wrote to {filename}"
    except Exception as e:
        return f"Error writing file: {str(e)}"


def read_file(filename: str) -> str:
    """
    Read content from a file.

    Args:
        filename: Name of the file to read

    Returns:
        File content or error message
    """
    try:
        with open(filename, 'r') as f:
            content = f.read()
        return f"Content of {filename}:\n{content}"
    except Exception as e:
        return f"Error reading file: {str(e)}"


def get_current_time() -> str:
    """
    Get the current date and time.

    Returns:
        Current date and time
    """
    now = datetime.now()
    return f"Current time: {now.strftime('%Y-%m-%d %H:%M:%S')}"


def get_weather(location: str) -> str:
    """
    Get weather for a location (simulated for demo).

    Args:
        location: City or location name

    Returns:
        Weather information
    """
    # Simulated weather data
    conditions = ["Sunny", "Cloudy", "Rainy", "Partly Cloudy"]
    temp = random.randint(60, 85)

    return f"Weather in {location}:\n" \
           f"Condition: {random.choice(conditions)}\n" \
           f"Temperature: {temp}°F ({int((temp-32)*5/9)}°C)\n" \
           f"(Simulated data for demo)"


# ============================================================================
# TOOL REGISTRY
# ============================================================================

# This maps tool names to their functions
TOOLS = {
    "calculate": calculate,
    "search_information": search_information,
    "write_file": write_file,
    "read_file": read_file,
    "get_current_time": get_current_time,
    "get_weather": get_weather,
}


# ============================================================================
# TOOL SCHEMAS FOR AI
# ============================================================================

# This describes the tools to the AI in a format it can understand
TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Calculate a mathematical expression",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "The mathematical expression to calculate, e.g., '2 + 2' or '10 * 5'"
                    }
                },
                "required": ["expression"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_information",
            "description": "Search for information on a topic",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "What to search for"
                    }
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Write content to a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string",
                        "description": "Name of the file to create"
                    },
                    "content": {
                        "type": "string",
                        "description": "Content to write to the file"
                    }
                },
                "required": ["filename", "content"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read content from a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string",
                        "description": "Name of the file to read"
                    }
                },
                "required": ["filename"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Get the current date and time",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get weather information for a location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "City or location name"
                    }
                },
                "required": ["location"]
            }
        }
    }
]


def execute_tool(tool_name: str, arguments: dict) -> str:
    """
    Execute a tool by name with given arguments.

    Args:
        tool_name: Name of the tool to execute
        arguments: Dictionary of arguments for the tool

    Returns:
        Result of the tool execution
    """
    if tool_name not in TOOLS:
        return f"Error: Tool '{tool_name}' not found"

    try:
        tool_function = TOOLS[tool_name]
        result = tool_function(**arguments)
        return result
    except Exception as e:
        return f"Error executing tool: {str(e)}"

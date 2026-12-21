from mcp.client.stdio import stdio_client
from database import log_agent_activity
import asyncio
import json
import requests
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:1.5b"

MCP_SERVER_FILE = Path(__file__).with_name("mcp_server.py")


SYSTEM_PROMPT = (
    "You are AgentDesk, a helpful local task and notes assistant. "
    "Use tools whenever the user requests an operation on tasks or notes. "
    "Never claim an operation succeeded unless its tool returned success. "
    "If a task ID is unclear, ask the user instead of guessing."
)


def convert_mcp_tools(mcp_tools):
    """Convert MCP tool definitions into Ollama tool definitions."""

    available_tools = []

    for tool in mcp_tools:
        available_tools.append({
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or "",
                "parameters": tool.input_schema
            }
        })

    return available_tools


def extract_tool_result(result):
    """Extract MCP tool output into a format Ollama can understand."""

    if result.is_error:
        return {
            "success": False,
            "message": "MCP tool execution failed."
        }

    output = []

    for item in result.content:
        if hasattr(item, "text"):
            output.append(item.text)

    return "\n".join(output) if output else "Tool executed successfully."


async def run_agent_async(user_message):

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(MCP_SERVER_FILE)]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            mcp_response = await session.list_tools()

            available_tools = convert_mcp_tools(
                mcp_response.tools
            )

            messages = [
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ]

            for _ in range(5):

                response = await asyncio.to_thread(
                    requests.post,
                    OLLAMA_URL,
                    json={
                        "model": MODEL,
                        "messages": messages,
                        "tools": available_tools,
                        "stream": False
                    },
                    timeout=120
                )

                response.raise_for_status()

                result = response.json()

                assistant_message = result["message"]

                messages.append(assistant_message)

                tool_calls = assistant_message.get(
                    "tool_calls", []
                )

                if not tool_calls:
                    return assistant_message.get(
                        "content",
                        "No response generated."
                    )

                for tool_call in tool_calls:

                    function_name = tool_call["function"]["name"]

                    arguments = tool_call["function"].get(
                        "arguments", {}
                    )

                    available_names = [
                        tool.name for tool in mcp_response.tools
                    ]

                    if function_name not in available_names:

                        tool_result = {
                            "success": False,
                            "message": "Unknown MCP tool."
                        }

                    else:

                        try:
                            mcp_result = await session.call_tool(
                                function_name,
                                arguments=arguments
                            )

                            tool_result = extract_tool_result(
                                mcp_result
                            )

                            log_agent_activity(
                                user_message,
                                function_name,
                                tool_result
                            )

                        except Exception as error:

                            tool_result = {
                                "success": False,
                                "message": str(error)
                            }

                    messages.append({
                        "role": "tool",
                        "tool_name": function_name,
                        "content": (
                            tool_result
                            if isinstance(tool_result, str)
                            else json.dumps(tool_result, default=str)
                        )
                    })

            return "I couldn't complete the request within the allowed tool steps."


def run_agent(user_message):
    """Synchronous entry point used by FastAPI."""

    return asyncio.run(run_agent_async(user_message))

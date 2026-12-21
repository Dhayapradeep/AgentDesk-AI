
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    server_file = Path(__file__).with_name("mcp_server.py")

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(server_file)]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:

            await session.initialize()

            response = await session.list_tools()

            print("\nConnected to AgentDesk MCP Server!")
            print("\nAvailable tools:")

            for tool in response.tools:
                print(f"- {tool.name}: {tool.description}")

            print("\nTesting MCP task retrieval...")

            result = await session.call_tool(
                "get_all_tasks",
                arguments={}
            )

            print("\nMCP Task Result:")

            for item in result.content:
                if hasattr(item, "text"):
                    print(item.text)

            print("\nIs error:", result.is_error)

            print("\nTesting exact task search...")

            result = await session.call_tool(
                "find_task",
                arguments={
                    "title": "Learn MCP architecture"
                }
            )

            print("\nTask Search Result:")

            for item in result.content:
                if hasattr(item, "text"):
                    print(item.text)

            print("\nIs error:", result.is_error)


if __name__ == "__main__":
    asyncio.run(main())

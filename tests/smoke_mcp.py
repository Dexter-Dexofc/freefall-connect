"""Exercise actual stdio MCP handshake without desktop access."""
import asyncio
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    root = Path(__file__).resolve().parents[1]
    params = StdioServerParameters(command=sys.executable, args=["-m", "freefall_connect.server"], cwd=str(root))
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            tools = await session.list_tools()
            names = {tool.name for tool in tools.tools}
            assert {"status", "screenshot", "click"} <= names, names
            result = await session.call_tool("status", {})
            assert not result.isError, result
            print("MCP handshake and status passed:", sorted(names))

if __name__ == "__main__":
    asyncio.run(main())

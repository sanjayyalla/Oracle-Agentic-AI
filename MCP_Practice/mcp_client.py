from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
import os

async def main():
    """
    This function creates an agent that can communicate with multiple MCP servers.
    """
    
    current_path = os.path.dirname(os.path.abspath(__file__))
    mcp_server_path = os.path.join(current_path, "mcp_server.py")
    
    client = MultiServerMCPClient(
        {
            "math":{
                "command": "python",
                "transport":"stdio",
                "args": [mcp_server_path]    
                }
        }
    )
    
    tools =await client.get_tools()
    for t in tools:
        print(f"Tool: {t.name}, Description: {t.description}")
        
if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
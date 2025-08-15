#!/usr/bin/env python3
"""
Simple test client for the calculator MCP server.
This demonstrates how to interact with the calculator server.
"""

import asyncio
import json
import subprocess
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def test_calculator():
    """Test the calculator MCP server."""
    
    # Start the calculator server as a subprocess
    server_params = StdioServerParameters(
        command="python",
        args=["calculator.py"]
    )
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize the session
            await session.initialize()
            
            # List available tools
            tools = await session.list_tools()
            print("Available tools:")
            for tool in tools:
                print(f"  - {tool.name}: {tool.description}")
            print()
            
            # Test addition
            result = await session.call_tool("add", {"a": 5, "b": 3})
            print(f"5 + 3 = {result.content[0].text}")
            
            # Test subtraction
            result = await session.call_tool("subtract", {"a": 10, "b": 4})
            print(f"10 - 4 = {result.content[0].text}")
            
            # Test multiplication
            result = await session.call_tool("multiply", {"a": 6, "b": 7})
            print(f"6 × 7 = {result.content[0].text}")
            
            # Test division
            result = await session.call_tool("divide", {"a": 15, "b": 3})
            print(f"15 ÷ 3 = {result.content[0].text}")
            
            # Test power
            result = await session.call_tool("power", {"base": 2, "exponent": 8})
            print(f"2^8 = {result.content[0].text}")
            
            # Test square root
            result = await session.call_tool("sqrt", {"number": 64})
            print(f"√64 = {result.content[0].text}")
            
            # Test error handling - division by zero
            try:
                result = await session.call_tool("divide", {"a": 10, "b": 0})
                print(f"10 ÷ 0 = {result.content[0].text}")
            except Exception as e:
                print(f"Division by zero handled: {e}")
            
            # Test error handling - negative square root
            result = await session.call_tool("sqrt", {"number": -4})
            print(f"√(-4) = {result.content[0].text}")


if __name__ == "__main__":
    asyncio.run(test_calculator())
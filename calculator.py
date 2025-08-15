#!/usr/bin/env python3
"""
Simple Calculator MCP Server

This implements a calculator as an MCP (Model Context Protocol) server,
providing basic arithmetic operations as tools that can be called by MCP clients.
"""

import asyncio
import math
from typing import Any
from mcp.server import Server
import mcp.server.stdio
import mcp.types as types


# Create the server instance
server = Server("calculator")


@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    """List available calculator tools."""
    return [
        types.Tool(
            name="add",
            description="Add two numbers together",
            inputSchema={
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "First number"},
                    "b": {"type": "number", "description": "Second number"}
                },
                "required": ["a", "b"]
            }
        ),
        types.Tool(
            name="subtract",
            description="Subtract second number from first number",
            inputSchema={
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "First number"},
                    "b": {"type": "number", "description": "Second number"}
                },
                "required": ["a", "b"]
            }
        ),
        types.Tool(
            name="multiply",
            description="Multiply two numbers together",
            inputSchema={
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "First number"},
                    "b": {"type": "number", "description": "Second number"}
                },
                "required": ["a", "b"]
            }
        ),
        types.Tool(
            name="divide",
            description="Divide first number by second number",
            inputSchema={
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "Dividend"},
                    "b": {"type": "number", "description": "Divisor"}
                },
                "required": ["a", "b"]
            }
        ),
        types.Tool(
            name="power",
            description="Raise first number to the power of second number",
            inputSchema={
                "type": "object",
                "properties": {
                    "base": {"type": "number", "description": "Base number"},
                    "exponent": {"type": "number", "description": "Exponent"}
                },
                "required": ["base", "exponent"]
            }
        ),
        types.Tool(
            name="sqrt",
            description="Calculate square root of a number",
            inputSchema={
                "type": "object",
                "properties": {
                    "number": {"type": "number", "description": "Number to find square root of"}
                },
                "required": ["number"]
            }
        )
    ]


@server.call_tool()
async def handle_call_tool(
    name: str, arguments: dict[str, Any] | None
) -> list[types.TextContent]:
    """Handle tool calls for calculator operations."""
    if arguments is None:
        raise ValueError("Arguments are required")
    
    try:
        if name == "add":
            result = arguments["a"] + arguments["b"]
            return [types.TextContent(type="text", text=str(result))]
        
        elif name == "subtract":
            result = arguments["a"] - arguments["b"]
            return [types.TextContent(type="text", text=str(result))]
        
        elif name == "multiply":
            result = arguments["a"] * arguments["b"]
            return [types.TextContent(type="text", text=str(result))]
        
        elif name == "divide":
            if arguments["b"] == 0:
                raise ValueError("Division by zero is not allowed")
            result = arguments["a"] / arguments["b"]
            return [types.TextContent(type="text", text=str(result))]
        
        elif name == "power":
            result = arguments["base"] ** arguments["exponent"]
            return [types.TextContent(type="text", text=str(result))]
        
        elif name == "sqrt":
            if arguments["number"] < 0:
                raise ValueError("Cannot calculate square root of negative number")
            result = math.sqrt(arguments["number"])
            return [types.TextContent(type="text", text=str(result))]
        
        else:
            raise ValueError(f"Unknown tool: {name}")
    
    except Exception as e:
        return [types.TextContent(type="text", text=f"Error: {str(e)}")]


async def main():
    """Main function to run the MCP server."""
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
# Calculator MCP Server

A simple calculator implemented as an MCP (Model Context Protocol) server for learning purposes.

## Features

This calculator provides the following operations as MCP tools:
- **add**: Add two numbers
- **subtract**: Subtract two numbers  
- **multiply**: Multiply two numbers
- **divide**: Divide two numbers (with zero division protection)
- **power**: Raise a number to a power
- **sqrt**: Calculate square root (with negative number protection)

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the MCP server:
   ```bash
   python calculator.py
   ```

## MCP Integration

This server can be integrated with MCP clients by configuring the `mcp_config.json` file in your MCP client settings.

## Learning MCP

This project demonstrates:
- How to create MCP tools with proper schemas
- Error handling in MCP servers
- Async/await patterns for MCP operations
- Standard input/output communication protocol
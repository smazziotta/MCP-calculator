# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a calculator MCP (Model Context Protocol) server implementation for learning MCP development. The calculator provides basic arithmetic operations as MCP tools that can be called by MCP clients.

## Development Commands

- Install dependencies: `pip install -r requirements.txt`
- Run the MCP server: `python calculator.py`
- Test Python syntax: `python -m py_compile calculator.py`

## Architecture

The project consists of:

- `calculator.py`: Main MCP server implementation with arithmetic tools
  - Uses the `mcp` library to create a standards-compliant MCP server
  - Implements 6 calculator tools: add, subtract, multiply, divide, power, sqrt
  - Includes proper error handling for edge cases (division by zero, negative square roots)
  - Uses async/await patterns for MCP protocol communication

- `mcp_config.json`: Configuration file for MCP clients to connect to this server
- `requirements.txt`: Python dependencies (mcp library)
- `README.md`: Project documentation and usage instructions

The server communicates via stdio and can be integrated with any MCP-compatible client.
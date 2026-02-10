#!/usr/bin/env python3
"""Test script to run the MCP server with stdio transport"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import and run with stdio
import asyncio
from cli import main, mcp

if __name__ == "__main__":
    try:
        asyncio.run(mcp.run())
    except KeyboardInterrupt:
        print("\nServer stopped.")

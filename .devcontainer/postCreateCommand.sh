#!/bin/bash
echo "🚀 Setting up FastMCP Dev Container..."

# Install uv (fast package manager)
pip install --upgrade pip uv

# Install FastMCP and tools
uv pip install fastmcp ruff black

echo "✅ FastMCP installed successfully!"
echo "Now you can run: fastmcp run src/server.py"
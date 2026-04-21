#!/usr/bin/env python3
"""MCP Server 启动入口"""
import asyncio
import sys
from pathlib import Path

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent))

from src.mcp_server import run_server


if __name__ == "__main__":
    print("Starting Arrivia Travel Recommendations MCP Server...", file=sys.stderr)
    asyncio.run(run_server())

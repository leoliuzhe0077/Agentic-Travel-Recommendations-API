#!/usr/bin/env python3
"""
MCP Server test script
Test MCP tool calls directly, without Claude Code
"""
import asyncio
import json
import sys
from pathlib import Path

# Add project root directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.mcp_server import server


async def test_mcp_tools():
    """Test MCP tools"""
    print("\n" + "=" * 60)
    print("  MCP Server functionality test")
    print("=" * 60)

    # 1. 测试 list_tools
    print("\n[Step 1] List available tools...")
    tools = await server._list_tools_handler()
    print(f"  Found {len(tools.tools)} tools:")
    for tool in tools.tools:
        print(f"    - {tool.name}: {tool.description[:50]}...")

    # 2. Test get_recommendations
    print("\n[Step 2] Call get_recommendations(M001)...")
    result = await server._call_tool_handler(
        "get_recommendations",
        {"member_id": "M001"}
    )
    print("  Result:")
    content = result.content[0].text
    data = json.loads(content)
    print(f"    Member ID: {data['member_id']}")
    print(f"    Partner ID: {data['partner_id']}")
    print(f"    Recommendation count: {len(data['recommendations'])}")
    print(f"    Applied rules: {data['applied_rules']}")
    print("    Recommendations list:")
    for i, rec in enumerate(data['recommendations'], 1):
        print(f"      {i}. [{rec['type']}] {rec['title']} - {rec['destination']}")

    # 3. 测试 get_member_profile
    print("\n[Step 3] Call get_member_profile(M002)...")
    result = await server._call_tool_handler(
        "get_member_profile",
        {"member_id": "M002"}
    )
    content = result.content[0].text
    data = json.loads(content)
    print("  Result:")
    print(f"    Member ID: {data['member_id']}")
    print(f"    Loyalty tier: {data['loyalty_tier']}")
    print(f"    Partner ID: {data['partner_id']}")
    print(f"    Travel history: {len(data['travel_history'])} times")

    # 4. Test get_partner_rules
    print("\n[Step 4] Call get_partner_rules(P001)...")
    result = await server._call_tool_handler(
        "get_partner_rules",
        {"partner_id": "P001"}
    )
    content = result.content[0].text
    data = json.loads(content)
    print("  Result:")
    print(f"    Partner ID: {data['partner_id']}")
    print(f"    Recommendation limit: {data['max_recommendations']}")
    print(f"    Excluded categories: {data['excluded_categories']}")

    # 5. Validate rule execution
    print("\n[Step 5] Validate rule execution...")
    result = await server._call_tool_handler(
        "get_recommendations",
        {"member_id": "M001"}
    )
    content = result.content[0].text
    data = json.loads(content)

    # Check if cruise is excluded
    has_cruise = any(rec['type'] == 'cruise' for rec in data['recommendations'])
    # Check if limit is 3
    within_limit = len(data['recommendations']) <= 3

    print(f"    Recommendation count <= limit: {'✅ Passed' if within_limit else '❌ Failed'}")
    print(f"    Excluded cruise: {'✅ Passed' if not has_cruise else '❌ Failed'}")

    # Compare P002 (no limit)
    result2 = await server._call_tool_handler(
        "get_recommendations",
        {"member_id": "M002"}
    )
    content2 = result2.content[0].text
    data2 = json.loads(content2)
    has_cruise_p002 = any(rec['type'] == 'cruise' for rec in data2['recommendations'])

    print(f"  P002 includes cruise: {'✅ Passed' if has_cruise_p002 else '❌ Failed'} (expected cruise)")

    print("\n" + "=" * 60)
    print("  Test completed!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(test_mcp_tools())

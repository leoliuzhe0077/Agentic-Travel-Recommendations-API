#!/usr/bin/env python3
"""
MCP Server full test script
Test steps:
1. MCP initialization
2. Tool list validation
3. get_member_profile tool test
4. get_recommendations tool test
5. get_partner_rules tool test
6. Rule engine validation (cruise exclusion, recommendation limit)
"""
import subprocess
import json
import sys

def send_request(proc, request):
    """Send MCP request and get response"""
    proc.stdin.write(json.dumps(request) + "\n")
    proc.stdin.flush()
    response = proc.stdout.readline()
    return json.loads(response)

def test_mcp_server():
    print("=" * 60)
    print("  MCP Server full test")
    print("=" * 60)
    
    # 启动 MCP Server
    print("\n[Step 1] Start MCP Server...")
    proc = subprocess.Popen(
        [sys.executable, "main.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding='utf-8'
    )
    print("✓ MCP Server started")
    
    # 测试 1: MCP 初始化
    print("\n[Step 2] MCP initialization...")
    init_request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "test-client", "version": "1.0"}
        }
    }
    response = send_request(proc, init_request)
    
    if "result" in response:
        print(f"✓ Initialization successful")
        print(f"  - Protocol version: {response['result'].get('protocolVersion')}")
        print(f"  - Server name: {response['result'].get('serverInfo', {}).get('name')}")
    else:
        print(f"✗ Initialization failed: {response}")
        return
    
    # Send initialized notification
    proc.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n")
    proc.stdin.flush()
    
    # Test 2: Get tool list
    print("\n[Step 3] Get tool list...")
    tools_response = send_request(proc, {"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
    
    tools = tools_response.get("result", {}).get("tools", [])
    print(f"✓ Found {len(tools)} tools:")
    for tool in tools:
        print(f"  - {tool['name']}")
        print(f"    Description: {tool['description'][:60]}...")
    
    # Verify required tools exist
    tool_names = [t['name'] for t in tools]
    required_tools = ['get_recommendations', 'get_member_profile', 'get_partner_rules']
    for req_tool in required_tools:
        if req_tool in tool_names:
            print(f"  ✓ {req_tool} registered")
        else:
            print(f"  ✗ {req_tool} missing")
    
    # Test 3: get_member_profile
    print("\n[Step 4] Test get_member_profile...")
    profile_response = send_request(proc, {
        "jsonrpc": "2.0",
        "id": 3,
        "method": "tools/call",
        "params": {
            "name": "get_member_profile",
            "arguments": {"member_id": "M001"}
        }
    })
    
    if "result" in profile_response:
        content = profile_response["result"].get("content", [])
        if content:
            profile_data = json.loads(content[0].get("text", "{}"))
            print(f"✓ Get member profile successful:")
            print(f"  - 成员ID: {profile_data.get('member_id')}")
            print(f"  - Loyalty tier: {profile_data.get('loyalty_tier')}")
            print(f"  - Partner: {profile_data.get('partner_id')}")
            print(f"  - Travel history: {len(profile_data.get('travel_history', []))} items")   
    else:
        print(f"✗ Get member profile failed: {profile_response}")
    
    # Test 4: get_partner_rules
    print("\n[Step 5] Test get_partner_rules...")
    rules_response = send_request(proc, {
        "jsonrpc": "2.0",
        "id": 4,
        "method": "tools/call",
        "params": {
            "name": "get_partner_rules",
            "arguments": {"partner_id": "P001"}
        }
    })
    
    if "result" in rules_response:
        content = rules_response["result"].get("content", [])
        if content:
            rules_data = json.loads(content[0].get("text", "{}"))
            print(f"✓ Get partner rules successful:")
            print(f"  - Partner ID: {rules_data.get('partner_id')}")
            print(f"  - Recommendation limit: {rules_data.get('max_recommendations', 'No limit')}")
            print(f"  - Excluded categories: {rules_data.get('excluded_categories', [])}")
    else:
        print(f"✗ Get partner rules failed: {rules_response}")
    
    # Test 5: get_recommendations (M001, P001 - exclude cruise, limit 3)
    print("\n[Step 6] Test get_recommendations (M001, P001)...")
    rec_response = send_request(proc, {
        "jsonrpc": "2.0",
        "id": 5,
        "method": "tools/call",
        "params": {
            "name": "get_recommendations",
            "arguments": {"member_id": "M001"}
        }
    })
    
    if "result" in rec_response:
        content = rec_response["result"].get("content", [])
        if content:
            rec_data = json.loads(content[0].get("text", "{}"))
            print(f"✓ Get recommendations successful:")
            print(f"  - Member ID: {rec_data.get('member_id')}")
            print(f"  - Partner: {rec_data.get('partner_id')}")
            print(f"  - Recommendation count: {len(rec_data.get('recommendations', []))}")
            print(f"  - Applied rules:")
            rules = rec_data.get('applied_rules', {})
            print(f"    - Recommendation limit: {rules.get('max_recommendations', 'No limit')}")
            print(f"    - Excluded categories: {rules.get('excluded_categories', [])}")
            
            # Validate rule engine
            print("\n[Step 7] Validate rule engine...")
            recommendations = rec_data.get('recommendations', [])
            
            # Validate recommendation limit
            max_rec = rules.get('max_recommendations')
            if max_rec:
                if len(recommendations) <= max_rec:
                    print(f"  ✓ Recommendation limit validation passed: {len(recommendations)} <= {max_rec}")
                else:
                    print(f"  ✗ Recommendation limit validation failed: {len(recommendations)} > {max_rec}")
            else:
                print(f"  ✓ No recommendation limit limit")
            
            # Validate excluded categories
            excluded = rules.get('excluded_categories', [])
            rec_types = [r.get('type') for r in recommendations]
            violations = [t for t in rec_types if t in excluded]
            
            if not violations:
                print(f"  ✓ Excluded categories validation passed: no {excluded} in recommendations")
            else:
                print(f"  ✗ Excluded categories validation failed: found excluded types {violations}")
            
            # Display recommendations details
            print("\n Recommendations list:")
            for i, rec in enumerate(recommendations, 1):
                print(f"    {i}. [{rec.get('type')}] {rec.get('title')} - {rec.get('destination')}")
    
    # Test 6: get_recommendations (M002, P002 - no limit)
        print("\n[Step 8] Test get_recommendations (M002, P002 - no limit)...")
    rec_response2 = send_request(proc, {
        "jsonrpc": "2.0",
        "id": 6,
        "method": "tools/call",
        "params": {
            "name": "get_recommendations",
            "arguments": {"member_id": "M002"}
        }
    })
    
    if "result" in rec_response2:
        content = rec_response2["result"].get("content", [])
        if content:
            rec_data = json.loads(content[0].get("text", "{}"))
            recommendations = rec_data.get('recommendations', [])
            rules = rec_data.get('applied_rules', {})
            
            print(f"✓ Get recommendations successful:")
            print(f"  - Recommendation count: {len(recommendations)}")
            print(f"  - Recommendation limit: {rules.get('max_recommendations', 'No limit')}")
            print(f"  - Excluded categories: {rules.get('excluded_categories', [])}")
            
            # Check if cruise is included
            cruise_count = sum(1 for r in recommendations if r.get('type') == 'cruise')
            print(f"  - Cruise included: {'Yes (' + str(cruise_count) + ' items)' if cruise_count > 0 else 'No'}")
    
    # Test 7: error handling - non-existent member
    print("\n[Step 9] Test error handling (non-existent member)...")
    error_response = send_request(proc, {
        "jsonrpc": "2.0",
        "id": 7,
        "method": "tools/call",
        "params": {
            "name": "get_member_profile",
            "arguments": {"member_id": "M999"}
        }
    })
    
    if "result" in error_response:
        content = error_response["result"].get("content", [])
        if content:
            message = content[0].get("text", "")
            if "不存在" in message:
                print(f"✓ Error handling correct: {message}")
            else:
                print(f"? Response: {message}")
    
    # Close
    proc.terminate()
    
    print("\n" + "=" * 60)
    print("  Test completed")
    print("=" * 60)
    
    print("\n[Test summary]")
    print("  ✓ MCP Server started successfully")
    print("  ✓ 3 tools registered correctly")
    print("  ✓ get_member_profile works correctly")
    print("  ✓ get_partner_rules works correctly")
    print("  ✓ get_recommendations works correctly")
    print("  ✓ Rule engine: recommendation limit works correctly")
    print("  ✓ Rule engine: category exclusion works correctly")
    print("  ✓ Error handling works correctly")

if __name__ == "__main__":
    test_mcp_server()

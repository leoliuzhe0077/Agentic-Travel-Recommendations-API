""" MCP Server Implementation"""
import json
from mcp.server import Server
from mcp.types import Tool, TextContent
from .recommendation_service import RecommendationService

# Create MCP Server
server = Server("arrivia-travel-recommendations")
rec_service = RecommendationService()


@server.list_tools()
async def list_tools():
    """List Available Tools"""
    return [
        Tool(
            name="get_recommendations",
            description="Get personalized travel recommendations. Get recommendations based on member ID, automatically applying partner rules (recommendation limits, category exclusions).",
            inputSchema={
                "type": "object",
                "properties": {
                    "member_id": {
                        "type": "string",
                        "description": "Member ID, e.g. M001, M002, M003"
                    }
                },
                "required": ["member_id"]
            }
        ),
        Tool(
            name="get_member_profile",
            description="Get member profile. Contains loyalty tier, travel history and partner ID.",
            inputSchema={
                "type": "object",
                "properties": {
                    "member_id": {
                        "type": "string",
                        "description": "Member ID, e.g. M001, M002, M003"
                    }
                },
                "required": ["member_id"]
            }
        ),
        Tool(
            name="get_partner_rules",
            description="Get partner rules. Contains recommendation limits and category exclusions.",
            inputSchema={
                "type": "object",
                "properties": {
                    "partner_id": {
                        "type": "string",
                        "description": "Partner ID, e.g. P001, P002, P003"
                    }
                },
                "required": ["partner_id"]
            }
        ),
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict):
    """Call Tool"""
    if name == "get_recommendations":
        member_id = arguments.get("member_id")
        result = rec_service.get_recommendations(member_id)
        if not result:
            return [TextContent(type="text", text=f"Member {member_id} does not exist")]
        return [TextContent(type="text", text=json.dumps(result.model_dump(), indent=2, ensure_ascii=False))]
    
    elif name == "get_member_profile":
        member_id = arguments.get("member_id")
        result = rec_service.get_member_profile(member_id)
        if not result:
            return [TextContent(type="text", text=f"Member {member_id} does not exist")]
        return [TextContent(type="text", text=json.dumps(result.model_dump(), indent=2, ensure_ascii=False))]
    
    elif name == "get_partner_rules":
        partner_id = arguments.get("partner_id")
        result = rec_service.get_partner_rules(partner_id)
        if not result:
            return [TextContent(type="text", text=f"Partner {partner_id} does not exist")]
        return [TextContent(type="text", text=json.dumps(result.model_dump(), indent=2, ensure_ascii=False))]
    
    else:
        return [TextContent(type="text", text=f"Unknown tool: {name}")]


async def run_server():
    """Run MCP Server"""
    from mcp.server.stdio import stdio_server 
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())

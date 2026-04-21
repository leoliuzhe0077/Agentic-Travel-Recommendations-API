#!/usr/bin/env python3
"""FastAPI HTTP Service (Optional REST API Interface)"""
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import uvicorn

from src.recommendation_service import RecommendationService

app = FastAPI(
    title="Agentic Travel Recommendations API",
    description="AI-driven personalized travel recommendations service",
    version="0.1.0",
)

rec_service = RecommendationService()


@app.get("/")
async def root():
    """Root Path"""
    return {
        "service": "Agentic Travel Recommendations API",
        "version": "0.1.0",
        "endpoints": [
            "/recommendations/{member_id}",
            "/members/{member_id}",
            "/partners/{partner_id}",
        ]
    }


@app.get("/recommendations/{member_id}")
async def get_recommendations(member_id: str):
    """Get personalized travel recommendations"""
    result = rec_service.get_recommendations(member_id)
    if not result:
        raise HTTPException(status_code=404, detail=f"Member {member_id} does not exist")
    return result.model_dump()


@app.get("/members/{member_id}")
async def get_member_profile(member_id: str):
    """Get member profile"""
    result = rec_service.get_member_profile(member_id)
    if not result:
        raise HTTPException(status_code=404, detail=f"Member {member_id} does not exist")
    return result.model_dump()


@app.get("/partners/{partner_id}")
async def get_partner_rules(partner_id: str):
    """Get partner rules"""
    result = rec_service.get_partner_rules(partner_id)
    if not result:
        raise HTTPException(status_code=404, detail=f"Partner {partner_id} does not exist")
    return result.model_dump()


@app.get("/health")
async def health_check():
    """Health Check"""
    return {"status": "healthy"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

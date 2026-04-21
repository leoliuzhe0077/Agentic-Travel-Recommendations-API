"""DataModels Defination"""
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel


class LoyaltyTier(str, Enum):
    """Loyalty Tier"""
    SILVER = "Silver"
    GOLD = "Gold"
    PLATINUM = "Platinum"


class BookingType(str, Enum):
    """Booking Type"""
    HOTEL = "hotel"
    FLIGHT = "flight"
    CRUISE = "cruise"
    CAR = "car"


class TravelHistory(BaseModel):
    """Travel History"""
    destination: str
    date: str
    type: BookingType


class MemberProfile(BaseModel):
    """Member Profile"""
    member_id: str
    loyalty_tier: LoyaltyTier
    travel_history: List[TravelHistory]
    partner_id: str


class PartnerRules(BaseModel):
    """Partner Rules"""
    partner_id: str
    max_recommendations: Optional[int] = None  # None means no limit
    excluded_categories: List[str] = []


class Recommendation(BaseModel):
    """Recommendation Item"""
    type: str
    destination: str
    title: str


class RecommendationResult(BaseModel):
    """Recommendation Result"""
    member_id: str
    partner_id: str
    recommendations: List[Recommendation]
    applied_rules: dict

"""Mock Services: Member Data Service and Partner Config Service"""
from typing import Dict, List, Optional
from .models import MemberProfile, PartnerRules, TravelHistory, LoyaltyTier, BookingType


# Mock Member Data
MEMBER_DATA: Dict[str, Dict] = {
    "M001": {
        "member_id": "M001",
        "loyalty_tier": LoyaltyTier.PLATINUM,
        "travel_history": [
            {"destination": "Paris", "date": "2025-12-15", "type": BookingType.HOTEL},
            {"destination": "Tokyo", "date": "2025-11-20", "type": BookingType.FLIGHT},
            {"destination": "Hawaii", "date": "2025-10-05", "type": BookingType.HOTEL},
        ],
        "partner_id": "P001",
    },
    "M002": {
        "member_id": "M002",
        "loyalty_tier": LoyaltyTier.GOLD,
        "travel_history": [
            {"destination": "New York", "date": "2025-12-01", "type": BookingType.FLIGHT},
            {"destination": "Miami", "date": "2025-11-10", "type": BookingType.HOTEL},
        ],
        "partner_id": "P002",
    },
    "M003": {
        "member_id": "M003",
        "loyalty_tier": LoyaltyTier.SILVER,
        "travel_history": [
            {"destination": "London", "date": "2025-12-20", "type": BookingType.FLIGHT},
        ],
        "partner_id": "P001",
    },
}

# Mock Partner Config
PARTNER_CONFIG: Dict[str, Dict] = {
    "P001": {
        "partner_id": "P001",
        "max_recommendations": 3,
        "excluded_categories": ["cruise"],  # Exclude cruise
    },
    "P002": {
        "partner_id": "P002",
        "max_recommendations": None,  # No limit
        "excluded_categories": [],
    },
    "P003": {
        "partner_id": "P003",
        "max_recommendations": 5,
        "excluded_categories": ["car"],
    },
}


class MemberDataService:
    """Member Data Service Mock"""
    
    def get_member(self, member_id: str) -> Optional[MemberProfile]:
        """Get Member Profile"""
        data = MEMBER_DATA.get(member_id)
        if not data:
            return None
        return MemberProfile(**data)


class PartnerConfigService:
    """Partner Config Service Mock"""
    
    def get_rules(self, partner_id: str) -> Optional[PartnerRules]:
        """Get Partner Rules""" 
        data = PARTNER_CONFIG.get(partner_id)
        if not data:
            return None
        return PartnerRules(**data)

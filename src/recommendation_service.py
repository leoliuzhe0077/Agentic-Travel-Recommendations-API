"""Recommendation Service"""
from typing import List, Optional
from .models import MemberProfile, Recommendation, RecommendationResult, PartnerRules
from .mock_services import MemberDataService, PartnerConfigService
from .rule_engine import RuleEngine


class RecommendationService:
    """Recommendation Service"""
    
    def __init__(self):
        self.member_service = MemberDataService()
        self.partner_service = PartnerConfigService()
        self.rule_engine = RuleEngine()
    
    def _generate_recommendations(self, member: MemberProfile) -> List[Recommendation]:
        """Generate recommendations based on member profile"""
        # Based on travel history generate recommendations
        recommendations = []
        
        # Simple recommendation logic: based on historical destinations
        destinations_seen = set()
        for travel in member.travel_history:
            destinations_seen.add(travel.destination)
        
        # Generate recommendations
        all_recommendations = [
            Recommendation(type="hotel", destination="Hawaii", title="Luxury Beach Resort"),
            Recommendation(type="flight", destination="Paris", title="Direct Flight to Paris"),
            Recommendation(type="cruise", destination="Caribbean", title="7-Day Caribbean Cruise"),
            Recommendation(type="car", destination="Los Angeles", title="Premium Car Rental"),
            Recommendation(type="hotel", destination="Tokyo", title="City Center Hotel"),
            Recommendation(type="flight", destination="New York", title="Business Class Flight"),
            Recommendation(type="cruise", destination="Mediterranean", title="Mediterranean Cruise"),
            Recommendation(type="car", destination="Miami", title="SUV Rental"),
        ]
        
        return all_recommendations
    
    def get_recommendations(self, member_id: str) -> Optional[RecommendationResult]:
        """Get personalized recommendations"""
        # 1. Get member profile
        member = self.member_service.get_member(member_id)
        if not member:
            return None
        
        # 2. Get partner rules
        rules = self.partner_service.get_rules(member.partner_id)
        if not rules:
            rules = PartnerRules(partner_id=member.partner_id)
        
        # 3. Generate recommendations
        recommendations = self._generate_recommendations(member)
        
        # 4. Apply rules
        filtered, applied_rules = self.rule_engine.apply_rules(recommendations, rules)
        
        return RecommendationResult(
            member_id=member.member_id,
            partner_id=member.partner_id,
            recommendations=filtered,
            applied_rules=applied_rules,
        )
    
    def get_member_profile(self, member_id: str) -> Optional[MemberProfile]:
        """Get member profile"""
        return self.member_service.get_member(member_id)
    
    def get_partner_rules(self, partner_id: str) -> Optional[PartnerRules]:
        """Get partner rules"""
        return self.partner_service.get_rules(partner_id)

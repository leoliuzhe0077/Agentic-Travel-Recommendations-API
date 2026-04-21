"""Rule Engine: Execute partner specific rules"""
from typing import List
from .models import PartnerRules, Recommendation


class RuleEngine:
    """Partner Rules Engine"""
    
    def apply_rules(
        self,
        recommendations: List[Recommendation],
        rules: PartnerRules
    ) -> tuple[List[Recommendation], dict]:
        """
        Apply partner rules
        
        Returns: (filtered recommendations, applied rules)
        """
        applied_rules = {
            "max_recommendations": rules.max_recommendations,
            "excluded_categories": rules.excluded_categories,
        }
        
        # 1. Category exclusion
        filtered = [
            rec for rec in recommendations
            if rec.type not in rules.excluded_categories
        ]
        
        # 2. Recommendation limit
        if rules.max_recommendations is not None:
            filtered = filtered[:rules.max_recommendations]
        
        return filtered, applied_rules

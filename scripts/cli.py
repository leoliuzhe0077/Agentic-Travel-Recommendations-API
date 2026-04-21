#!/usr/bin/env python3
"""CLI demo: end-to-end recommendation process"""
import argparse
import json
import sys
from pathlib import Path

# Add project root directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.recommendation_service import RecommendationService


def cmd_recommend(args):
    """Get recommendations"""
    service = RecommendationService()
    result = service.get_recommendations(args.member_id)
    
    if not result:
        print(f"Error: member {args.member_id} does not exist")
        return 1
    
    print(f"\n=== Member {args.member_id} personalized recommendations ===")
    print(f"Partner: {result.partner_id}")
    print(f"\nApplied rules:")
    print(f"  - Recommendation limit: {result.applied_rules['max_recommendations'] or 'No limit'}")
    print(f"  - Excluded categories: {result.applied_rules['excluded_categories'] or 'None'}")
    print(f"\nRecommendation list ({len(result.recommendations)} items):")
    for i, rec in enumerate(result.recommendations, 1):
        print(f"  {i}. [{rec.type}] {rec.title} - {rec.destination}")
    
    return 0


def cmd_profile(args):
    """Get member profile"""
    service = RecommendationService()
    result = service.get_member_profile(args.member_id)
    
    if not result:
        print(f"Error: member {args.member_id} does not exist")
        return 1
    
    print(f"\n=== Member profile ===")
    print(f"Member ID: {result.member_id}")
    print(f"Loyalty tier: {result.loyalty_tier.value}")
    print(f"Partner: {result.partner_id}")
    print(f"\nTravel history ({len(result.travel_history)} items):")
    for travel in result.travel_history:
        print(f"  - {travel.destination} ({travel.type.value}) - {travel.date}")
    
    return 0


def cmd_rules(args):
    """Get partner rules"""
    service = RecommendationService()
    result = service.get_partner_rules(args.partner_id)
    
    if not result:
        print(f"Error: partner {args.partner_id} does not exist")
        return 1
    
    print(f"\n=== Partner rules ===")
    print(f"Partner ID: {result.partner_id}")
    print(f"Recommendation limit: {result.max_recommendations or 'No limit'}")
    print(f"Excluded categories: {result.excluded_categories or 'None'}")
    
    return 0


def cmd_demo(args):
    """Run end-to-end demo"""
    print("\n" + "=" * 60)
    print("  Agentic Travel Recommendations API - End-to-end demo")
    print("=" * 60)
    
    service = RecommendationService()
    
    # Demo 1: P001 member (exclude cruise, limit 3)
    print("\n   [Scenario 1] Member M001 (Partner P001 - exclude cruise, limit 3 recommendations)")
    result = service.get_recommendations("M001")
    print(f"   Loyalty tier: {service.get_member_profile('M001').loyalty_tier.value}")
    print(f"   Excluded categories: {result.applied_rules['excluded_categories']}")
    print(f"   Recommendation limit: {len(result.recommendations)} (limit: {result.applied_rules['max_recommendations']})")
    for rec in result.recommendations:
        print(f"    - [{rec.type}] {rec.title}")
    
    # Demo 2: P002 member (no limit)
    print("\n   [Scenario 2] Member M002 (Partner P002 - no limit)")
    result = service.get_recommendations("M002")
    print("\n   [Scenario 3] Verify cruise exclusion rule")
    cruise_count = sum(1 for r in result.recommendations if r.type == "cruise")
    print(f"   Cruise included: {'Yes' if cruise_count > 0 else 'No'} (P002 no exclusion)")
    
    result = service.get_recommendations("M001")
    cruise_count = sum(1 for r in result.recommendations if r.type == "cruise")
    print(f"   Cruise included: {'Yes' if cruise_count > 0 else 'No'} (P001 exclude cruise)")
    
    print("\n" + "=" * 60)
    print("   Demo completed")
    print("=" * 60)
    
    return 0


def main():
    parser = argparse.ArgumentParser(
        description="Agentic Travel Recommendations API CLI"
    )
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # recommend command
    p_rec = subparsers.add_parser("recommend", help="Get personalized recommendations")
    p_rec.add_argument("--member-id", required=True, help="Member ID")
    p_rec.set_defaults(func=cmd_recommend)
    
    # profile command
    p_prof = subparsers.add_parser("profile", help="Get member profile")
    p_prof.add_argument("--member-id", required=True, help="Member ID")
    p_prof.set_defaults(func=cmd_profile)
    
    # rules command
    p_rules = subparsers.add_parser("rules", help="Get partner rules")
    p_rules.add_argument("--partner-id", required=True, help="Partner ID")
    p_rules.set_defaults(func=cmd_rules)
    
    # demo command
    p_demo = subparsers.add_parser("demo", help="Run end-to-end demo")
    p_demo.set_defaults(func=cmd_demo)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 1
    
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
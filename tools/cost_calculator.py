"""Cost estimation tool for holiday planning."""
from typing import List, Dict, Any

# Average daily costs by destination type (USD)
COST_DATABASE = {
    "budget": {"food": 30, "transport": 15, "activities": 20},
    "mid_range": {"food": 60, "transport": 30, "activities": 50},
    "luxury": {"food": 150, "transport": 80, "activities": 100}
}

# Destination-specific cost multipliers
DESTINATION_MULTIPLIERS = {
    "paris": 1.3,
    "london": 1.4,
    "new york": 1.5,
    "tokyo": 1.2,
    "bangkok": 0.6,
    "bali": 0.5,
    "default": 1.0
}


def calculate_trip_costs(
    destination: str,
    num_days: int,
    num_people: int,
    accommodation_cost_per_night: float,
    budget_level: str = "mid_range",
    include_breakdown: bool = True
) -> Dict[str, Any]:
    """
    Calculate estimated trip costs.
    
    Args:
        destination: Destination city/country
        num_days: Number of days
        num_people: Number of travelers
        accommodation_cost_per_night: Hotel cost per night
        budget_level: Budget level (budget, mid_range, luxury)
        include_breakdown: Whether to include detailed breakdown
    
    Returns:
        Cost estimation breakdown
    """
    daily_costs = COST_DATABASE.get(budget_level, COST_DATABASE["mid_range"])
    
    # Get destination multiplier
    dest_key = destination.lower().split(",")[0].strip()
    multiplier = DESTINATION_MULTIPLIERS.get(dest_key, DESTINATION_MULTIPLIERS["default"])
    
    # Calculate costs with multiplier
    accommodation_total = accommodation_cost_per_night * num_days
    food_total = daily_costs["food"] * num_days * num_people * multiplier
    transport_total = daily_costs["transport"] * num_days * num_people * multiplier
    activities_total = daily_costs["activities"] * num_days * num_people * multiplier
    
    subtotal = accommodation_total + food_total + transport_total + activities_total
    
    # Add 10% buffer for unexpected expenses
    buffer = subtotal * 0.10
    total = subtotal + buffer
    
    result = {
        "status": "success",
        "destination": destination,
        "num_days": num_days,
        "num_people": num_people,
        "budget_level": budget_level,
        "total_estimated_cost": round(total, 2),
        "currency": "USD"
    }
    
    if include_breakdown:
        result["breakdown"] = {
            "accommodation": {
                "per_night": accommodation_cost_per_night,
                "total": round(accommodation_total, 2)
            },
            "food": {
                "per_day_per_person": round(daily_costs["food"] * multiplier, 2),
                "total": round(food_total, 2)
            },
            "local_transport": {
                "per_day_per_person": round(daily_costs["transport"] * multiplier, 2),
                "total": round(transport_total, 2)
            },
            "activities": {
                "per_day_per_person": round(daily_costs["activities"] * multiplier, 2),
                "total": round(activities_total, 2)
            },
            "buffer": round(buffer, 2)
        }
        result["per_person_cost"] = round(total / num_people, 2)
    
    return result


def estimate_daily_itinerary_cost(
    activities: List[Dict[str, Any]],
    transport_mode: str = "public_transit"
) -> Dict[str, Any]:
    """
    Estimate costs for a specific daily itinerary.
    
    Args:
        activities: List of activities with estimated costs
        transport_mode: Mode of transport
    
    Returns:
        Daily cost breakdown
    """
    transport_costs = {
        "walking": 0,
        "public_transit": 10,
        "taxi": 30,
        "rental_car": 50
    }
    
    activity_cost = sum(a.get("estimated_cost", 0) for a in activities)
    transport = transport_costs.get(transport_mode, 10)
    meals = 40  # Average daily meal cost
    
    total = activity_cost + transport + meals
    
    return {
        "status": "success",
        "activities_cost": activity_cost,
        "transport_cost": transport,
        "meals_cost": meals,
        "total_daily_cost": total
    }

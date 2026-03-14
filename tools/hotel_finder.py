"""Hotel finder tool using Google Places API."""
import os
import googlemaps
from typing import Dict, Any


def find_hotels(
    location: str,
    check_in: str,
    check_out: str,
    max_price: int = 200,
    min_rating: float = 4.0,
    num_results: int = 5
) -> Dict[str, Any]:
    """
    Find hotels in a specified location.
    
    Args:
        location: City or area to search (e.g., "Paris, France")
        check_in: Check-in date (YYYY-MM-DD)
        check_out: Check-out date (YYYY-MM-DD)
        max_price: Maximum price per night in USD
        min_rating: Minimum rating (1-5)
        num_results: Number of hotels to return
    
    Returns:
        Dictionary with list of hotels and their details
    """
    api_key = os.getenv("GOOGLE_MAPS_API_KEY")
    if not api_key or api_key == "your_google_maps_api_key_here":
        # Return mock data if no API key is set
        return {
            "status": "mock_data",
            "message": "Using mock data. Set GOOGLE_MAPS_API_KEY in .env for real data.",
            "location": location,
            "check_in": check_in,
            "check_out": check_out,
            "hotels_found": 3,
            "hotels": [
                {
                    "name": "Grand Hotel Paris",
                    "address": "123 Champs-Élysées, Paris, France",
                    "rating": 4.5,
                    "total_reviews": 1250,
                    "price_level": 3,
                    "estimated_price_per_night": 180,
                    "location": {"lat": 48.8566, "lng": 2.3522}
                },
                {
                    "name": "Boutique Hotel Le Marais",
                    "address": "45 Rue de Rivoli, Paris, France",
                    "rating": 4.3,
                    "total_reviews": 890,
                    "price_level": 2,
                    "estimated_price_per_night": 120,
                    "location": {"lat": 48.8575, "lng": 2.3584}
                },
                {
                    "name": "Budget Stay Montmartre",
                    "address": "78 Rue Lepic, Paris, France",
                    "rating": 4.1,
                    "total_reviews": 650,
                    "price_level": 1,
                    "estimated_price_per_night": 75,
                    "location": {"lat": 48.8867, "lng": 2.3431}
                }
            ]
        }
    
    try:
        gmaps = googlemaps.Client(key=api_key)
        
        # Search for hotels
        places_result = gmaps.places(
            query=f"hotels in {location}",
            type="lodging"
        )
        
        hotels = []
        for place in places_result.get("results", [])[:num_results]:
            # Get place details
            details = gmaps.place(place["place_id"], fields=[
                "name", "formatted_address", "rating", 
                "user_ratings_total", "price_level", "geometry"
            ])
            
            result = details.get("result", {})
            rating = result.get("rating", 0)
            
            if rating >= min_rating:
                # Estimate price based on price_level
                price_level = result.get("price_level", 2)
                estimated_price = price_level * 50 + 50  # Rough estimate
                
                if estimated_price <= max_price:
                    hotels.append({
                        "name": result.get("name"),
                        "address": result.get("formatted_address"),
                        "rating": rating,
                        "total_reviews": result.get("user_ratings_total"),
                        "price_level": price_level,
                        "estimated_price_per_night": estimated_price,
                        "location": result.get("geometry", {}).get("location")
                    })
        
        return {
            "status": "success",
            "location": location,
            "check_in": check_in,
            "check_out": check_out,
            "hotels_found": len(hotels),
            "hotels": hotels
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "location": location
        }

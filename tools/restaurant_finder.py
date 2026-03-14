"""Restaurant finder tool using Google Places API."""
import os
import googlemaps
from typing import Dict, Any


def find_restaurants(
    location: str,
    cuisine: str = "",
    max_price: int = 2,
    min_rating: float = 4.0,
    num_results: int = 10
) -> Dict[str, Any]:
    """
    Find restaurants in a specified location.
    
    Args:
        location: Area to search (e.g., "Near Eiffel Tower, Paris")
        cuisine: Type of cuisine (e.g., "Italian", "French", "local")
        max_price: Maximum price level (0-4, where 4 is most expensive)
        min_rating: Minimum rating (1-5)
        num_results: Number of restaurants to return
    
    Returns:
        Dictionary with list of restaurants
    """
    api_key = os.getenv("GOOGLE_MAPS_API_KEY")
    if not api_key or api_key == "your_google_maps_api_key_here":
        # Return mock data if no API key is set
        cuisine_filter = cuisine.lower() if cuisine else ""
        mock_restaurants = [
            {
                "name": "Le Petit Bistro",
                "address": "12 Rue de la Paix, Paris",
                "rating": 4.6,
                "total_reviews": 523,
                "price_level": 2,
                "price_estimate": "$$",
                "cuisine": "French",
                "open_now": True
            },
            {
                "name": "Pasta Paradise",
                "address": "34 Avenue des Champs-Élysées, Paris",
                "rating": 4.4,
                "total_reviews": 892,
                "price_level": 2,
                "price_estimate": "$$",
                "cuisine": "Italian",
                "open_now": True
            },
            {
                "name": "Sushi Zen",
                "address": "56 Rue Saint-Honoré, Paris",
                "rating": 4.5,
                "total_reviews": 445,
                "price_level": 3,
                "price_estimate": "$$$",
                "cuisine": "Japanese",
                "open_now": False
            },
            {
                "name": "Local Café",
                "address": "89 Boulevard Saint-Germain, Paris",
                "rating": 4.2,
                "total_reviews": 1203,
                "price_level": 1,
                "price_estimate": "$",
                "cuisine": "Café",
                "open_now": True
            },
            {
                "name": "Taj Mahal Indian",
                "address": "23 Rue du Faubourg, Paris",
                "rating": 4.3,
                "total_reviews": 678,
                "price_level": 2,
                "price_estimate": "$$",
                "cuisine": "Indian",
                "open_now": True
            }
        ]
        
        # Filter by cuisine if specified
        if cuisine_filter:
            filtered = [r for r in mock_restaurants if cuisine_filter in r["cuisine"].lower()]
        else:
            filtered = mock_restaurants
            
        return {
            "status": "mock_data",
            "message": "Using mock data. Set GOOGLE_MAPS_API_KEY in .env for real data.",
            "location": location,
            "cuisine": cuisine,
            "restaurants_found": len(filtered[:num_results]),
            "restaurants": filtered[:num_results]
        }
    
    try:
        gmaps = googlemaps.Client(key=api_key)
        
        query = f"restaurants {cuisine} in {location}".strip()
        places_result = gmaps.places(query=query, type="restaurant")
        
        restaurants = []
        for place in places_result.get("results", [])[:num_results]:
            details = gmaps.place(place["place_id"], fields=[
                "name", "formatted_address", "rating", 
                "user_ratings_total", "price_level", "opening_hours"
            ])
            
            result = details.get("result", {})
            rating = result.get("rating", 0)
            price_level = result.get("price_level", 2)
            
            if rating >= min_rating and price_level <= max_price:
                restaurants.append({
                    "name": result.get("name"),
                    "address": result.get("formatted_address"),
                    "rating": rating,
                    "total_reviews": result.get("user_ratings_total"),
                    "price_level": price_level,
                    "price_estimate": "$" * (price_level + 1) if price_level else "$$",
                    "open_now": result.get("opening_hours", {}).get("open_now")
                })
        
        return {
            "status": "success",
            "location": location,
            "cuisine": cuisine,
            "restaurants_found": len(restaurants),
            "restaurants": restaurants
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "location": location
        }

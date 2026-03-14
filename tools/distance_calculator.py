"""Distance and route calculator."""
import os
import googlemaps
from typing import List, Dict, Any


def calculate_distances(
    origin: str,
    destinations: List[str],
    mode: str = "transit"
) -> Dict[str, Any]:
    """
    Calculate distances and travel times between locations.
    
    Args:
        origin: Starting location
        destinations: List of destination locations
        mode: Travel mode (driving, walking, transit, bicycling)
    
    Returns:
        Dictionary with distances and durations
    """
    api_key = os.getenv("GOOGLE_MAPS_API_KEY")
    if not api_key or api_key == "your_google_maps_api_key_here":
        # Return mock data if no API key is set
        results = []
        for dest in destinations:
            # Generate mock distances based on string length as a simple randomizer
            distance_km = len(origin) + len(dest) % 10 + 2
            duration_min = distance_km * 5
            
            results.append({
                "destination": dest,
                "distance_text": f"{distance_km} km",
                "distance_meters": distance_km * 1000,
                "duration_text": f"{duration_min} mins",
                "duration_seconds": duration_min * 60
            })
        
        return {
            "status": "mock_data",
            "message": "Using mock data. Set GOOGLE_MAPS_API_KEY in .env for real data.",
            "origin": origin,
            "mode": mode,
            "results": results
        }
    
    try:
        gmaps = googlemaps.Client(key=api_key)
        
        # Calculate distances
        matrix = gmaps.distance_matrix(
            origins=[origin],
            destinations=destinations,
            mode=mode
        )
        
        results = []
        if matrix["rows"]:
            elements = matrix["rows"][0]["elements"]
            for i, dest in enumerate(destinations):
                elem = elements[i]
                if elem["status"] == "OK":
                    results.append({
                        "destination": dest,
                        "distance_text": elem["distance"]["text"],
                        "distance_meters": elem["distance"]["value"],
                        "duration_text": elem["duration"]["text"],
                        "duration_seconds": elem["duration"]["value"]
                    })
        
        return {
            "status": "success",
            "origin": origin,
            "mode": mode,
            "results": results
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "origin": origin
        }


def optimize_route(
    locations: List[str],
    start_location: str,
    end_location: str = None
) -> Dict[str, Any]:
    """
    Find the optimal route through multiple locations.
    
    Args:
        locations: List of waypoints to visit
        start_location: Starting point
        end_location: Ending point (defaults to start if not provided)
    
    Returns:
        Optimized route with total distance and duration
    """
    api_key = os.getenv("GOOGLE_MAPS_API_KEY")
    end = end_location or start_location
    
    if not api_key or api_key == "your_google_maps_api_key_here":
        # Return mock optimized route
        waypoint_order = list(range(len(locations)))
        optimized_stops = locations
        
        total_distance = len(locations) * 5  # Rough estimate
        total_duration = len(locations) * 15  # Rough estimate
        
        legs = []
        current = start_location
        for loc in optimized_stops:
            legs.append({
                "from": current,
                "to": loc,
                "distance": f"{len(current) % 10 + 2} km",
                "duration": f"{(len(current) % 10 + 2) * 5} mins"
            })
            current = loc
        
        legs.append({
            "from": current,
            "to": end,
            "distance": f"{len(current) % 10 + 2} km",
            "duration": f"{(len(current) % 10 + 2) * 5} mins"
        })
        
        return {
            "status": "mock_data",
            "message": "Using mock data. Set GOOGLE_MAPS_API_KEY in .env for real data.",
            "optimized_order": optimized_stops,
            "total_distance_km": total_distance,
            "total_duration_min": total_duration,
            "legs": legs
        }
    
    try:
        gmaps = googlemaps.Client(key=api_key)
        
        # Get directions with waypoints
        directions = gmaps.directions(
            origin=start_location,
            destination=end,
            waypoints=locations,
            optimize_waypoints=True
        )
        
        if directions:
            route = directions[0]
            legs = route["legs"]
            
            total_distance = sum(leg["distance"]["value"] for leg in legs)
            total_duration = sum(leg["duration"]["value"] for leg in legs)
            
            # Get optimized order
            waypoint_order = route.get("waypoint_order", [])
            optimized_stops = [locations[i] for i in waypoint_order]
            
            return {
                "status": "success",
                "optimized_order": optimized_stops,
                "total_distance_km": round(total_distance / 1000, 2),
                "total_duration_min": round(total_duration / 60, 2),
                "legs": [
                    {
                        "from": leg["start_address"],
                        "to": leg["end_address"],
                        "distance": leg["distance"]["text"],
                        "duration": leg["duration"]["text"]
                    }
                    for leg in legs
                ]
            }
        
        return {"status": "error", "message": "Could not calculate route"}
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

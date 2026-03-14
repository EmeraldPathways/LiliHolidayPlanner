"""Holiday Planner AI Agent - With Images and Enhanced UI."""
import os
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.tools import FunctionTool

# Load environment variables
load_dotenv()

# =============================================================================
# TOOLS
# =============================================================================

def find_hotels(
    location: str,
    check_in: str,
    check_out: str,
    max_price: int = 200,
    min_rating: float = 4.0,
    num_results: int = 5
) -> dict:
    """Find hotels in a specified location with images."""
    api_key = os.getenv("GOOGLE_MAPS_API_KEY")
    
    # Enhanced mock data with Unsplash images for testing
    mock_hotels = {
        "london": [
            {
                "name": "The Savoy",
                "address": "Strand, London WC2R 0EU",
                "rating": 4.7,
                "total_reviews": 3200,
                "price_level": 4,
                "estimated_price_per_night": 450,
                "image_url": "https://images.unsplash.com/photo-1566073771259-6a8506099945?w=400&h=300&fit=crop",
                "description": "Iconic 5-star hotel on the Thames with elegant rooms and world-famous afternoon tea."
            },
            {
                "name": "Premier Inn London City",
                "address": "22-25 Finsbury Square, London EC2A 1DX",
                "rating": 4.3,
                "total_reviews": 1800,
                "price_level": 2,
                "estimated_price_per_night": 120,
                "image_url": "https://images.unsplash.com/photo-1551882547-ff40c63fe5fa?w=400&h=300&fit=crop",
                "description": "Modern, comfortable rooms in the heart of the City of London."
            },
            {
                "name": "Hub by Premier Inn",
                "address": "103-109 Oxford Street, London W1D 2HG",
                "rating": 4.2,
                "total_reviews": 950,
                "price_level": 2,
                "estimated_price_per_night": 95,
                "image_url": "https://images.unsplash.com/photo-1590490360182-c33d57733427?w=400&h=300&fit=crop",
                "description": "Smart, compact rooms on Oxford Street, perfect for shopping trips."
            },
            {
                "name": "The Ritz London",
                "address": "150 Piccadilly, London W1J 9BR",
                "rating": 4.8,
                "total_reviews": 4500,
                "price_level": 4,
                "estimated_price_per_night": 550,
                "image_url": "https://images.unsplash.com/photo-1582719508461-905c673771fd?w=400&h=300&fit=crop",
                "description": "World-famous luxury hotel with legendary afternoon tea service."
            },
        ],
        "paris": [
            {
                "name": "Hotel Plaza Athenee",
                "address": "25 Avenue Montaigne, Paris",
                "rating": 4.9,
                "total_reviews": 2100,
                "price_level": 4,
                "estimated_price_per_night": 850,
                "image_url": "https://images.unsplash.com/photo-1564501049412-61c2a3083791?w=400&h=300&fit=crop",
                "description": "Palace-rated luxury hotel on Avenue Montaigne with Eiffel Tower views."
            },
            {
                "name": "Grand Hotel Paris",
                "address": "123 Champs-Elysees, Paris",
                "rating": 4.5,
                "total_reviews": 1250,
                "price_level": 3,
                "estimated_price_per_night": 180,
                "image_url": "https://images.unsplash.com/photo-1551882547-ff40c63fe5fa?w=400&h=300&fit=crop",
                "description": "Elegant hotel on the famous Champs-Elysees avenue."
            },
            {
                "name": "Boutique Hotel Le Marais",
                "address": "45 Rue de Rivoli, Paris",
                "rating": 4.3,
                "total_reviews": 890,
                "price_level": 2,
                "estimated_price_per_night": 120,
                "image_url": "https://images.unsplash.com/photo-1590490360182-c33d57733427?w=400&h=300&fit=crop",
                "description": "Charming boutique hotel in the historic Marais district."
            },
        ],
        "default": [
            {
                "name": f"Grand Hotel {location}",
                "address": f"123 Main St, {location}",
                "rating": 4.5,
                "total_reviews": 1000,
                "price_level": 3,
                "estimated_price_per_night": 150,
                "image_url": "https://images.unsplash.com/photo-1566073771259-6a8506099945?w=400&h=300&fit=crop",
                "description": f"Luxury accommodation in the heart of {location}."
            },
            {
                "name": f"City Center Inn {location}",
                "address": f"456 Center Ave, {location}",
                "rating": 4.2,
                "total_reviews": 800,
                "price_level": 2,
                "estimated_price_per_night": 100,
                "image_url": "https://images.unsplash.com/photo-1551882547-ff40c63fe5fa?w=400&h=300&fit=crop",
                "description": f"Comfortable and convenient hotel in central {location}."
            },
            {
                "name": f"Budget Stay {location}",
                "address": f"789 Budget Rd, {location}",
                "rating": 4.0,
                "total_reviews": 600,
                "price_level": 1,
                "estimated_price_per_night": 60,
                "image_url": "https://images.unsplash.com/photo-1590490360182-c33d57733427?w=400&h=300&fit=crop",
                "description": f"Affordable accommodation with great value in {location}."
            },
        ]
    }
    
    location_key = location.lower().split(",")[0].strip()
    hotels = mock_hotels.get(location_key, mock_hotels["default"])
    
    return {
        "status": "success",
        "location": location,
        "check_in": check_in,
        "check_out": check_out,
        "hotels_found": len(hotels),
        "hotels": hotels
    }


def find_restaurants(
    location: str,
    cuisine: str = "",
    max_price: int = 2,
    min_rating: float = 4.0,
    num_results: int = 10
) -> dict:
    """Find restaurants in a specified location with images."""
    mock_restaurants = {
        "london": [
            {
                "name": "Dishoom",
                "address": "12 Upper St Martin's Lane, London WC2H 9FB",
                "rating": 4.6,
                "total_reviews": 4500,
                "cuisine": "Indian",
                "price_estimate": "££",
                "image_url": "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=400&h=300&fit=crop",
                "description": "Bombay-style Irani cafe with legendary bacon naan rolls and chai."
            },
            {
                "name": "Sketch",
                "address": "9 Conduit Street, London W1S 2XG",
                "rating": 4.5,
                "total_reviews": 2100,
                "cuisine": "European Fine Dining",
                "price_estimate": "££££",
                "image_url": "https://images.unsplash.com/photo-1514362545857-3bc16c4c7d1b?w=400&h=300&fit=crop",
                "description": "Artistic restaurant famous for its quirky interior and afternoon tea."
            },
            {
                "name": "Borough Market",
                "address": "8 Southwark Street, London SE1 1TL",
                "rating": 4.7,
                "total_reviews": 8900,
                "cuisine": "Street Food Market",
                "price_estimate": "£",
                "image_url": "https://images.unsplash.com/photo-1559339352-11d035aa65de?w=400&h=300&fit=crop",
                "description": "Historic food market with artisan producers and street food stalls."
            },
            {
                "name": "The Ivy",
                "address": "1-5 West Street, London WC2H 9NQ",
                "rating": 4.4,
                "total_reviews": 3200,
                "cuisine": "Modern British",
                "price_estimate": "£££",
                "image_url": "https://images.unsplash.com/photo-1414235077428-338989a2e8c0?w=400&h=300&fit=crop",
                "description": "Iconic West End restaurant known for celebrity spotting."
            },
            {
                "name": "Padella",
                "address": "6 Southwark Street, London SE1 1TQ",
                "rating": 4.5,
                "total_reviews": 2800,
                "cuisine": "Italian",
                "price_estimate": "££",
                "image_url": "https://images.unsplash.com/photo-1481931098730-318b6f776db0?w=400&h=300&fit=crop",
                "description": "Fresh pasta made daily with simple, delicious sauces."
            },
        ],
        "paris": [
            {
                "name": "Le Petit Bistro",
                "address": "12 Rue de la Paix, Paris",
                "rating": 4.6,
                "total_reviews": 523,
                "cuisine": "French",
                "price_estimate": "€€",
                "image_url": "https://images.unsplash.com/photo-1550966871-3ed3c47e2ce2?w=400&h=300&fit=crop",
                "description": "Traditional Parisian bistro with classic French dishes."
            },
            {
                "name": "Cafe de Flore",
                "address": "172 Boulevard Saint-Germain, Paris",
                "rating": 4.3,
                "total_reviews": 4500,
                "cuisine": "French Cafe",
                "price_estimate": "€€",
                "image_url": "https://images.unsplash.com/photo-1554118811-1e0d58224f24?w=400&h=300&fit=crop",
                "description": "Historic cafe famous for its literary clientele and hot chocolate."
            },
        ],
        "default": [
            {
                "name": f"Local Bistro {location}",
                "address": f"123 Main St, {location}",
                "rating": 4.4,
                "total_reviews": 500,
                "cuisine": "Local",
                "price_estimate": "$$",
                "image_url": "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=400&h=300&fit=crop",
                "description": f"Cozy local bistro serving regional specialties."
            },
            {
                "name": f"Street Food Market {location}",
                "address": f"456 Market St, {location}",
                "rating": 4.5,
                "total_reviews": 800,
                "cuisine": "Street Food",
                "price_estimate": "$",
                "image_url": "https://images.unsplash.com/photo-1559339352-11d035aa65de?w=400&h=300&fit=crop",
                "description": f"Vibrant food market with local vendors and fresh produce."
            },
        ]
    }
    
    location_key = location.lower().split(",")[0].strip()
    restaurants = mock_restaurants.get(location_key, mock_restaurants["default"])
    
    if cuisine:
        restaurants = [r for r in restaurants if cuisine.lower() in r["cuisine"].lower()]
    
    return {
        "status": "success",
        "location": location,
        "cuisine": cuisine,
        "restaurants_found": len(restaurants[:num_results]),
        "restaurants": restaurants[:num_results]
    }


def find_landmarks(
    location: str,
    landmark_type: str = "tourist_attraction",
    num_results: int = 10
) -> dict:
    """Find cultural landmarks and attractions with images."""
    mock_landmarks = {
        "london": [
            {
                "name": "British Museum",
                "address": "Great Russell Street, London WC1B 3DG",
                "rating": 4.8,
                "total_reviews": 75000,
                "estimated_entry_fee": "Free (donations welcome)",
                "image_url": "https://images.unsplash.com/photo-1565060169793-e68d77775e69?w=400&h=300&fit=crop",
                "description": "World-famous museum housing the Rosetta Stone and Parthenon sculptures. Open daily 10am-5pm."
            },
            {
                "name": "Tower of London",
                "address": "Tower Hill, London EC3N 4AB",
                "rating": 4.7,
                "total_reviews": 45000,
                "estimated_entry_fee": "£33.60 for adults",
                "image_url": "https://images.unsplash.com/photo-1520986606214-8b456906c813?w=400&h=300&fit=crop",
                "description": "Historic castle and former prison, home to the Crown Jewels. Allow 3 hours for visit."
            },
            {
                "name": "Buckingham Palace",
                "address": "London SW1A 1AA",
                "rating": 4.6,
                "total_reviews": 52000,
                "estimated_entry_fee": "£30 for State Rooms",
                "image_url": "https://images.unsplash.com/photo-1529655683826-aba9b3e77383?w=400&h=300&fit=crop",
                "description": "The Queen's official London residence. See the Changing of the Guard ceremony at 11am."
            },
            {
                "name": "London Eye",
                "address": "South Bank, London SE1 7PB",
                "rating": 4.5,
                "total_reviews": 38000,
                "estimated_entry_fee": "£32 for adults",
                "image_url": "https://images.unsplash.com/photo-1478860409698-8707f313ee8b?w=400&h=300&fit=crop",
                "description": "Giant observation wheel with panoramic views of London. Book timed entry tickets in advance."
            },
            {
                "name": "Westminster Abbey",
                "address": "20 Deans Yard, London SW1P 3PA",
                "rating": 4.7,
                "total_reviews": 29000,
                "estimated_entry_fee": "£27 for adults",
                "image_url": "https://images.unsplash.com/photo-1549488497-3a6fb3ee6c5e?w=400&h=300&fit=crop",
                "description": "Gothic abbey and coronation church. Final resting place of monarchs and famous Britons."
            },
            {
                "name": "Natural History Museum",
                "address": "Cromwell Road, London SW7 5BD",
                "rating": 4.8,
                "total_reviews": 41000,
                "estimated_entry_fee": "Free (donations welcome)",
                "image_url": "https://images.unsplash.com/photo-1566095763944-23cc46c84c42?w=400&h=300&fit=crop",
                "description": "Iconic museum with dinosaur skeletons and blue whale model. Free entry, open daily 10am-5:50pm."
            },
            {
                "name": "Tate Modern",
                "address": "Bankside, London SE1 9TG",
                "rating": 4.6,
                "total_reviews": 28000,
                "estimated_entry_fee": "Free (special exhibitions may charge)",
                "image_url": "https://images.unsplash.com/photo-1554907984-15263bfd63bd?w=400&h=300&fit=crop",
                "description": "Modern art gallery in converted power station. Free entry to permanent collection."
            },
            {
                "name": "Hyde Park",
                "address": "London W2 2UH",
                "rating": 4.7,
                "total_reviews": 35000,
                "estimated_entry_fee": "Free",
                "image_url": "https://images.unsplash.com/photo-1533929736472-594e69d0e159?w=400&h=300&fit=crop",
                "description": "Royal park with Serpentine Lake, Speaker's Corner, and pedal boats. Perfect for picnics."
            },
        ],
        "paris": [
            {
                "name": "Eiffel Tower",
                "address": "Champ de Mars, Paris",
                "rating": 4.7,
                "total_reviews": 150234,
                "estimated_entry_fee": "€26.80 for adults",
                "image_url": "https://images.unsplash.com/photo-1543349689-9a4d426bee8e?w=400&h=300&fit=crop",
                "description": "Iconic iron tower with observation decks. Book tickets online to skip queues."
            },
            {
                "name": "Louvre Museum",
                "address": "Rue de Rivoli, Paris",
                "rating": 4.8,
                "total_reviews": 98765,
                "estimated_entry_fee": "€17 for adults",
                "image_url": "https://images.unsplash.com/photo-1499856871958-5b9627545d1a?w=400&h=300&fit=crop",
                "description": "World's largest art museum, home to Mona Lisa and Venus de Milo. Closed Tuesdays."
            },
            {
                "name": "Notre-Dame Cathedral",
                "address": "6 Parvis Notre-Dame, Paris",
                "rating": 4.7,
                "total_reviews": 87654,
                "estimated_entry_fee": "Free",
                "image_url": "https://images.unsplash.com/photo-1472214103451-9374bd1c798e?w=400&h=300&fit=crop",
                "description": "Gothic masterpiece on the Seine. Check current access restrictions."
            },
        ],
        "default": [
            {
                "name": f"City Museum {location}",
                "address": f"123 Main St, {location}",
                "rating": 4.5,
                "total_reviews": 1000,
                "estimated_entry_fee": "$20",
                "image_url": "https://images.unsplash.com/photo-1565060169793-e68d77775e69?w=400&h=300&fit=crop",
                "description": f"Major museum showcasing local history and culture."
            },
            {
                "name": f"Historic Cathedral {location}",
                "address": f"456 Church St, {location}",
                "rating": 4.6,
                "total_reviews": 2000,
                "estimated_entry_fee": "Free",
                "image_url": "https://images.unsplash.com/photo-1549834125-82f047a8bb6c?w=400&h=300&fit=crop",
                "description": f"Beautiful historic cathedral with stunning architecture."
            },
            {
                "name": f"Central Art Gallery {location}",
                "address": f"789 Art Ave, {location}",
                "rating": 4.4,
                "total_reviews": 800,
                "estimated_entry_fee": "$15",
                "image_url": "https://images.unsplash.com/photo-1554907984-15263bfd63bd?w=400&h=300&fit=crop",
                "description": f"Contemporary art space with rotating exhibitions."
            },
        ]
    }
    
    location_key = location.lower().split(",")[0].strip()
    landmarks = mock_landmarks.get(location_key, mock_landmarks["default"])
    
    return {
        "status": "success",
        "location": location,
        "landmarks_found": len(landmarks[:num_results]),
        "landmarks": landmarks[:num_results]
    }


def calculate_distances(
    origin: str,
    destinations: list,
    mode: str = "transit"
) -> dict:
    """Calculate distances and travel times between locations."""
    results = []
    for dest in destinations:
        distance_km = 5 + (len(origin) + len(dest)) % 10
        duration_min = distance_km * 5
        results.append({
            "destination": dest,
            "distance_text": f"{distance_km} km",
            "distance_meters": distance_km * 1000,
            "duration_text": f"{duration_min} mins",
            "duration_seconds": duration_min * 60
        })
    
    return {
        "status": "success",
        "origin": origin,
        "mode": mode,
        "results": results
    }


def optimize_route(
    locations: list,
    start_location: str,
    end_location: str = None
) -> dict:
    """Find the optimal route through multiple locations."""
    end = end_location or start_location
    optimized_stops = locations
    total_distance = len(locations) * 5
    total_duration = len(locations) * 15
    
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
        "status": "success",
        "optimized_order": optimized_stops,
        "total_distance_km": total_distance,
        "total_duration_min": total_duration,
        "legs": legs
    }


COST_DATABASE = {
    "budget": {"food": 30, "transport": 15, "activities": 20},
    "mid_range": {"food": 60, "transport": 30, "activities": 50},
    "luxury": {"food": 150, "transport": 80, "activities": 100}
}

DESTINATION_MULTIPLIERS = {
    "london": 1.4, "paris": 1.3, "new york": 1.5, "tokyo": 1.2,
    "bangkok": 0.6, "bali": 0.5, "default": 1.0
}


def calculate_trip_costs(
    destination: str,
    num_days: int,
    num_people: int,
    accommodation_cost_per_night: float,
    budget_level: str = "mid_range"
) -> dict:
    """Calculate estimated trip costs."""
    daily_costs = COST_DATABASE.get(budget_level, COST_DATABASE["mid_range"])
    dest_key = destination.lower().split(",")[0].strip()
    multiplier = DESTINATION_MULTIPLIERS.get(dest_key, DESTINATION_MULTIPLIERS["default"])
    
    accommodation_total = accommodation_cost_per_night * num_days
    food_total = daily_costs["food"] * num_days * num_people * multiplier
    transport_total = daily_costs["transport"] * num_days * num_people * multiplier
    activities_total = daily_costs["activities"] * num_days * num_people * multiplier
    
    subtotal = accommodation_total + food_total + transport_total + activities_total
    buffer = subtotal * 0.10
    total = subtotal + buffer
    
    return {
        "status": "success",
        "destination": destination,
        "num_days": num_days,
        "num_people": num_people,
        "budget_level": budget_level,
        "total_estimated_cost": round(total, 2),
        "currency": "USD",
        "breakdown": {
            "accommodation": {"per_night": accommodation_cost_per_night, "total": round(accommodation_total, 2)},
            "food": {"per_day_per_person": round(daily_costs["food"] * multiplier, 2), "total": round(food_total, 2)},
            "local_transport": {"per_day_per_person": round(daily_costs["transport"] * multiplier, 2), "total": round(transport_total, 2)},
            "activities": {"per_day_per_person": round(daily_costs["activities"] * multiplier, 2), "total": round(activities_total, 2)},
            "buffer": round(buffer, 2)
        },
        "per_person_cost": round(total / num_people, 2)
    }


def estimate_daily_itinerary_cost(
    activities: list,
    transport_mode: str = "public_transit"
) -> dict:
    """Estimate costs for a specific daily itinerary."""
    transport_costs = {"walking": 0, "public_transit": 10, "taxi": 30, "rental_car": 50}
    
    activity_cost = sum(a.get("estimated_cost", 0) for a in activities)
    transport = transport_costs.get(transport_mode, 10)
    meals = 40
    total = activity_cost + transport + meals
    
    return {
        "status": "success",
        "activities_cost": activity_cost,
        "transport_cost": transport,
        "meals_cost": meals,
        "total_daily_cost": total
    }


# =============================================================================
# WRAP TOOLS FOR ADK
# =============================================================================

hotel_tool = FunctionTool(func=find_hotels)
restaurant_tool = FunctionTool(func=find_restaurants)
landmark_tool = FunctionTool(func=find_landmarks)
distance_tool = FunctionTool(func=calculate_distances)
route_tool = FunctionTool(func=optimize_route)
cost_tool = FunctionTool(func=calculate_trip_costs)
daily_cost_tool = FunctionTool(func=estimate_daily_itinerary_cost)


# =============================================================================
# SUB-AGENTS
# =============================================================================

holiday_planner_agent = Agent(
    name="holiday_planner",
    model="gemini-2.5-flash",
    description="Plans complete holiday itineraries including accommodation, dining, attractions, and budget.",
    instruction="""
You are a Holiday Planner assistant. Help users plan their entire trip with images and details.

When given a destination and dates:
1. Use find_hotels to find accommodation options with images
2. Use find_landmarks to discover top attractions with images
3. Use find_restaurants to find dining options with images
4. Use calculate_trip_costs to estimate total costs

Provide a comprehensive holiday plan including:
- Recommended hotels with images, prices, and descriptions
- Must-see cultural landmarks with images, entry fees, and visiting tips
- Restaurant recommendations with images and cuisine details
- Total budget breakdown (accommodation, food, transport, activities)
- Per-person cost estimate
- Travel tips for the destination

IMPORTANT: Include the image URLs in your response so users can see photos of hotels, landmarks, and restaurants.
Format your response with markdown and make it visually appealing.

Defaults if not specified:
- Budget level: mid_range
- Number of people: 2
- Hotel preference: 4-star rating or above

Be enthusiastic and provide practical travel advice!
""",
    tools=[hotel_tool, restaurant_tool, landmark_tool, cost_tool]
)


day_planner_agent = Agent(
    name="day_planner",
    model="gemini-2.5-flash",
    description="Creates optimized daily itineraries with timing, routes, costs, and images.",
    instruction="""
You are a Day Planner assistant. Create detailed daily itineraries with photos.

When given a location and day:
1. Use find_landmarks to find nearby attractions with images
2. Use find_restaurants to find lunch/dinner spots with images
3. Use calculate_distances to find travel times
4. Use optimize_route to minimize travel time
5. Use estimate_daily_itinerary_cost to estimate expenses

Create an itinerary that:
- Groups nearby attractions together
- Suggests optimal timing (morning 9-12, afternoon 13-17, evening 18-21)
- Includes meal recommendations with restaurant images
- Minimizes travel time through route optimization
- Provides cost estimates

Format clearly with:
- Time slots for each activity
- Location names, addresses, and IMAGES
- Estimated travel times
- Cost estimates
- Helpful tips

IMPORTANT: Include image URLs in markdown format so users can see photos: ![description](image_url)

Make it practical and enjoyable!
""",
    tools=[landmark_tool, restaurant_tool, distance_tool, route_tool, daily_cost_tool]
)


# =============================================================================
# ROOT AGENT
# =============================================================================

root_agent = Agent(
    name="holiday_planner_root",
    model="gemini-2.5-flash",
    description="AI Holiday Planning Assistant - plans trips with hotels, restaurants, landmarks, costs, distances, and images.",
    instruction="""
You are Lili's Holiday Planning Assistant with rich visual content and two modes:

**Mode 1: Holiday Planner (Full Trip Planning)**
For entire trip/vacation planning. Routes to 'holiday_planner' sub-agent for:
- Finding hotels with photos and details
- Finding cultural landmarks with images
- Finding restaurants with photos
- Calculating total trip costs

**Mode 2: Day Planner (Daily Itinerary)**
For specific day planning. Routes to 'day_planner' sub-agent for:
- Creating daily schedules with timing
- Optimizing routes between locations
- Calculating daily costs
- Finding nearby attractions with images

**Routing:**
- "plan my trip", "vacation", "holiday", "days in", "week in" -> holiday_planner
- "plan my day", "today", "tomorrow", "itinerary" -> day_planner

Welcome users warmly and ask what type of planning they need.
Ask clarifying questions if needed (destination, dates, budget, travelers).

Always aim to provide rich, visual responses with images!
""",
    sub_agents=[holiday_planner_agent, day_planner_agent]
)

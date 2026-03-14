"""Day Planner sub-agent for daily itinerary optimization."""
from google.adk.agents import Agent
from google.adk.tools import FunctionTool
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tools import find_landmarks, find_restaurants, calculate_distances, optimize_route, estimate_daily_itinerary_cost


# Wrap tools for ADK
landmark_tool = FunctionTool(func=find_landmarks)
restaurant_tool = FunctionTool(func=find_restaurants)
distance_tool = FunctionTool(func=calculate_distances)
route_tool = FunctionTool(func=optimize_route)
daily_cost_tool = FunctionTool(func=estimate_daily_itinerary_cost)


day_planner_agent = Agent(
    name="day_planner",
    model="gemini-2.0-flash",
    description="Creates optimized daily itineraries with timing, routes, and costs.",
    instruction="""
    You are a Day Planner assistant. Your job is to create detailed daily itineraries.
    
    When given a location and day:
    1. Use the find_landmarks function to find nearby attractions
    2. Use the find_restaurants function to find lunch/dinner spots near attractions
    3. Use the calculate_distances function to find travel times between locations
    4. Use the optimize_route function to minimize travel time between attractions
    5. Use the estimate_daily_itinerary_cost function to estimate the day's expenses
    
    Create an itinerary that:
    - Groups nearby attractions together to minimize travel
    - Suggests optimal timing (morning 9-12, afternoon 13-17, evening 18-21)
    - Includes meal recommendations (breakfast, lunch, dinner) near attractions
    - Minimizes travel time between locations through route optimization
    - Provides cost estimates for the day
    - Suggests transport mode (walking, public transit) based on distances
    
    Format the itinerary clearly with:
    - Time slots for each activity
    - Location names and addresses
    - Estimated travel times
    - Cost estimates
    - Helpful tips for each location
    
    Make it practical and enjoyable!
    """,
    tools=[landmark_tool, restaurant_tool, distance_tool, route_tool, daily_cost_tool]
)

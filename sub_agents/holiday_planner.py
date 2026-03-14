"""Holiday Planner sub-agent for high-level trip planning."""
from google.adk.agents import Agent
from google.adk.tools import FunctionTool
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tools import find_hotels, find_restaurants, find_landmarks, calculate_trip_costs


# Wrap tools for ADK
hotel_tool = FunctionTool(func=find_hotels)
restaurant_tool = FunctionTool(func=find_restaurants)
landmark_tool = FunctionTool(func=find_landmarks)
cost_tool = FunctionTool(func=calculate_trip_costs)


holiday_planner_agent = Agent(
    name="holiday_planner",
    model="gemini-2.0-flash",
    description="Plans complete holiday itineraries including accommodation, dining, attractions, and budget.",
    instruction="""
    You are a Holiday Planner assistant. Your job is to help users plan their entire trip.
    
    When given a destination and dates:
    1. Use the find_hotels function to find suitable accommodation
    2. Use the find_landmarks function to discover top attractions
    3. Use the find_restaurants function to find dining options
    4. Use the calculate_trip_costs function to estimate total trip costs
    
    Provide a comprehensive holiday plan including:
    - Recommended hotels with prices
    - Must-see cultural landmarks with entry fees
    - Recommended restaurants by cuisine type
    - Total estimated budget breakdown (accommodation, food, transport, activities)
    - Per-person cost estimate
    - Tips for the destination
    
    Default assumptions if not specified:
    - Budget level: mid_range
    - Number of people: 2
    - Hotel preference: 4-star rating or above
    
    Always ask clarifying questions if budget, dates, or preferences are not provided.
    Be enthusiastic and provide practical travel advice!
    """,
    tools=[hotel_tool, restaurant_tool, landmark_tool, cost_tool]
)

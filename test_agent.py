"""Simple test to check if agent works."""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Test API key
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key or api_key == "your_gemini_api_key_here":
    print("ERROR: GOOGLE_API_KEY not set properly!")
    print("Current value:", api_key)
else:
    print("GOOGLE_API_KEY is set:", api_key[:20] + "...")

# Test imports
try:
    from agent import root_agent
    print("SUCCESS: Agent imported successfully!")
    print("Agent name:", root_agent.name)
    print("Sub-agents:", [a.name for a in root_agent.sub_agents])
    print("Tools on root:", [t.name if hasattr(t, 'name') else str(t) for t in (root_agent.tools or [])])
except Exception as e:
    print("ERROR importing agent:", e)
    import traceback
    traceback.print_exc()

# 🏖️ Holiday Planning AI Agent

An AI-powered holiday planning agent built with Google ADK that helps users plan trips by finding hotels, restaurants, cultural landmarks, calculating costs, and optimizing routes.

## ✨ Features

### Mode 1: Holiday Planner
- Full trip planning with accommodation options
- Cultural landmarks discovery
- Restaurant recommendations
- Complete budget breakdown

### Mode 2: Day Planner
- Daily itinerary optimization
- Route planning with distances
- Timing suggestions
- Daily cost estimates

## 🛠️ Tools Available

| Tool | Description |
|------|-------------|
| `find_hotels` | Search hotels by location, price, rating |
| `find_restaurants` | Find dining by cuisine, budget, location |
| `find_landmarks` | Discover cultural attractions |
| `calculate_distances` | Calculate travel times |
| `optimize_route` | Find optimal route through multiple locations |
| `calculate_trip_costs` | Estimate total trip budget |
| `estimate_daily_itinerary_cost` | Calculate daily expenses |

## 🚀 Quick Start

### 1. Set Up Virtual Environment

```bash
# Create virtual environment
python -m venv .venv

# Activate (Windows PowerShell)
.venv\Scripts\Activate.ps1

# Activate (Windows CMD)
.venv\Scripts\activate.bat

# Activate (macOS/Linux)
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Keys

Edit `.env` file with your API keys:

```bash
# Get Gemini API key: https://aistudio.google.com/app/apikey
GOOGLE_API_KEY=your_gemini_api_key_here

# Get Maps API key: https://console.cloud.google.com/apis/credentials
# Enable: Places API, Distance Matrix API, Directions API
GOOGLE_MAPS_API_KEY=your_google_maps_api_key_here
```

### 4. Run the Agent

```bash
# Navigate to parent directory
cd ..

# Run with terminal interface
adk run holiday_planner

# Or run with web interface
adk web
# Open http://localhost:8000 and select 'holiday_planner'
```

## 💬 Example Prompts

### Holiday Planner Mode
```
"Plan a 5-day trip to Paris for 2 people with a budget of $3000"
```

```
"I want to visit London for a week in June. Find me hotels and top attractions."
```

### Day Planner Mode
```
"Plan my day in Paris today. I want to see museums and try French cuisine."
```

```
"What should I do tomorrow in Tokyo? I like temples and sushi."
```

## 📁 Project Structure

```
holiday_planner/
├── agent.py                    # Root agent with routing
├── sub_agents/
│   ├── holiday_planner.py      # Full trip planning mode
│   └── day_planner.py          # Daily itinerary mode
├── tools/
│   ├── hotel_finder.py         # Google Places API
│   ├── restaurant_finder.py    # Dining options
│   ├── landmark_finder.py      # Cultural attractions
│   ├── distance_calculator.py  # Routes & distances
│   └── cost_calculator.py      # Budget estimation
├── .env                        # API keys
└── requirements.txt            # Dependencies
```

## 🔑 API Keys Required

| Service | URL | Purpose |
|---------|-----|---------|
| Google AI Studio | https://aistudio.google.com/app/apikey | Gemini LLM |
| Google Cloud Console | https://console.cloud.google.com/apis/credentials | Maps APIs |

### Enable Google Maps APIs:
1. Go to [Google Cloud Console](https://console.cloud.google.com/apis/credentials)
2. Enable these APIs:
   - Places API
   - Distance Matrix API
   - Directions API

## 📝 Notes

- The agent includes **mock data** that works without API keys for testing
- Set your `GOOGLE_MAPS_API_KEY` to get real data from Google Places
- Google Places API has usage limits on the free tier
- Hotel prices are estimates (real-time pricing requires booking partner APIs)

## 🐛 Troubleshooting

**Issue: `ModuleNotFoundError: No module named 'google.adk'`**
- Solution: Make sure virtual environment is activated and run `pip install google-adk`

**Issue: `GOOGLE_API_KEY not found`**
- Solution: Check that `.env` file exists and contains valid API key

**Issue: Agent not showing in `adk web`**
- Solution: Run `adk web` from the parent directory (where holiday_planner folder is located)

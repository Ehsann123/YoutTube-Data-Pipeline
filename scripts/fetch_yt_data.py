import requests
import json
import os
from datetime import datetime

# Configuration
API_KEY = "MY-API-KEY"  # Replace with your key
REGION_CODE = "PK"
MAX_RESULTS = 50
OUTPUT_FILE = os.path.join("data", "trending_data.json")

def fetch_trending_videos():
    url = "https://www.googleapis.com/youtube/v3/videos"
    params = {
        "part": "snippet,statistics",
        "chart": "mostPopular",
        "regionCode": REGION_CODE,
        "maxResults": MAX_RESULTS,
        "key": API_KEY
    }

    response = requests.get(url, params=params)

    if response.status_code == 200:
        data = response.json()
        timestamp = datetime.now().isoformat()
        with open(OUTPUT_FILE, "w") as f:
            json.dump({"fetched_at": timestamp, "items": data["items"]}, f, indent=2)
        print(f"✅ Trending data saved to {OUTPUT_FILE}")
    else:
        print(f"❌ Failed to fetch data: {response.status_code} - {response.text}")

if __name__ == "__main__":
    fetch_trending_videos()


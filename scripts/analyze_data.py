import json
import pandas as pd
import os

INPUT_FILE = os.path.join("data", "trending_data.json")
OUTPUT_FILE = os.path.join("data", "video_summary.csv")

def analyze_trending_data():
    with open(INPUT_FILE, "r") as f:
        data = json.load(f)["items"]

    video_data = []
    for item in data:
        snippet = item["snippet"]
        stats = item["statistics"]

        video_data.append({
            "title": snippet.get("title"),
            "channel_title": snippet.get("channelTitle"),
            "published_at": snippet.get("publishedAt"),
            "category_id": snippet.get("categoryId"),
            "view_count": int(stats.get("viewCount", 0)),
            "like_count": int(stats.get("likeCount", 0)),
            "comment_count": int(stats.get("commentCount", 0)),
        })

    df = pd.DataFrame(video_data)
    df = df.sort_values(by="view_count", ascending=False)

    df.to_csv(OUTPUT_FILE, index=False)
    print(f"✅ Video summary saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    analyze_trending_data()

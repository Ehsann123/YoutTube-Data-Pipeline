import pandas as pd
import google.generativeai as genai
import os
import json

CSV_FILE = os.path.join("data", "video_summary.csv")
OUTPUT_FILE = os.path.join("data", "content_ideas.json")
API_KEY = os.getenv("GEMINI_API_KEY")  # Set this in your environment

def load_gemini_model():
    genai.configure(api_key=API_KEY)
    return genai.GenerativeModel("models/gemini-2.0-flash")

def generate_prompt(video):
    return (
        f"A YouTube video titled '{video['title']}' by '{video['channel_title']}' "
        f"has {video['view_count']} views. Suggest 3 creative content ideas that "
        f"could perform well in the same niche."
    )

def generate_content_ideas():
    df = pd.read_csv(CSV_FILE)
    top_videos = df.head(5)  # Change this number to get more or fewer ideas

    model = load_gemini_model()
    results = []

    for _, video in top_videos.iterrows():
        prompt = generate_prompt(video)
        response = model.generate_content(prompt)
        ideas = response.text.strip()
        results.append({
            "video_title": video["title"],
            "ideas": ideas
        })

    with open(OUTPUT_FILE, "w") as f:
        json.dump(results, f, indent=2)

    print(f"✅ Content ideas saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_content_ideas()

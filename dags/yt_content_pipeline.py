from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import os
import sys

# Add the project root to Python path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

print("Project Root:", project_root)
print("Project Root Exists:", os.path.exists(project_root))

# Now import from scripts package
try:
    from scripts.fetch_yt_data import fetch_trending_videos
    from scripts.analyze_data import analyze_trending_data as summarize_video_data
    from scripts.gemini_prompt import generate_content_ideas
    print("All imports successful!")
except ImportError as e:
    print(f"Import error: {e}")

default_args = {
    'owner': 'airflow',
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Define DAG
with DAG(
    dag_id='yt_content_idea_pipeline',
    default_args=default_args,
    description='Weekly pipeline to get YouTube data and generate content ideas using Gemini',
    schedule_interval='@weekly',
    start_date=datetime(2025, 8, 7),
    catchup=False,
) as dag:

    fetch_data = PythonOperator(
        task_id='fetch_youtube_data',
        python_callable=fetch_trending_videos,
    )

    summarize_data = PythonOperator(
        task_id='summarize_video_data',
        python_callable=summarize_video_data,
    )

    generate_ideas = PythonOperator(
        task_id='generate_content_ideas',
        python_callable=generate_content_ideas,
    )

    # Set task order
    fetch_data >> summarize_data >> generate_ideas
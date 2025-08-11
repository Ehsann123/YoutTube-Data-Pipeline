import pandas as pd
import google.generativeai as genai
import os
import json

def get_available_models():
    genai.configure(api_key='AIzaSyC2kxJQzf7io20e4PfrWNvpkEOjbStNWpI')
    models = genai.list_models()
    for model in models:
        print(f"The model name is: {model.name}")

if __name__ == "__main__":
    get_available_models()

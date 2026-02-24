import json
from datetime import date
import os

def save_data(processed_articles):

    today = str(date.today())

    os.makedirs("../data", exist_ok=True)

    with open(f"../data/{today}.json", "w", encoding="utf-8") as f:
        json.dump(processed_articles, f, indent=4, ensure_ascii=False)
import os
import pandas as pd
import requests
from dotenv import load_dotenv
from pandas import json_normalize
from datetime import datetime

# Load API key
load_dotenv()
API_KEY = os.getenv("NYT_API_KEY")

year = 2025
month = 12

url = f"https://api.nytimes.com/svc/archive/v1/{year}/{month}.json?api-key={API_KEY}"
resp = requests.get(url)
data = resp.json()

if "response" in data:
    articles = data["response"]["docs"]
    print(f"Total articles retrieved: {len(articles)}")

    df = json_normalize(articles)

    # Build normalized DataFrame
    records = []
    for idx, (_, row) in enumerate(df.iterrows(), start=1):
        section = row.get('section_name') or ''
        # Normalize section
        section = section.lower()
        if section.startswith('u.s.') or section == 'u.s.':
            section = 'us'
        elif section.startswith('world'):
            section = 'world'

        records.append({
            "Id": idx,
            "date": datetime.strptime(row['pub_date'][:10], "%Y-%m-%d").strftime("%d-%m-%Y"),
            "outlet": "NYT",
            "type": section,
            "headline": row.get('headline.main') or ''
        })

    df_simple = pd.DataFrame(records)
    df_simple.to_csv(f'datasets/raw/nyt_archive_raw.csv', index=False)
    print("Normalized CSV saved!")
else:
    print("Error: no 'response' key in JSON")

import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime, timedelta

START_DATE = datetime(2025, 12, 1)
END_DATE = datetime(2025, 12, 31)

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

all_items = []
id_counter = 1

current_date = START_DATE

while current_date <= END_DATE:

    url = f"https://www.washingtonpost.com/sitemap/{current_date.strftime('%Y/%m/%d')}/"

    print(f"Scraping {url}")

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("  → Failed to load page")
        current_date += timedelta(days=1)
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    headlines = soup.select('ul[data-testid="sitemap-stories"] li a')

    print(f"  → Found {len(headlines)} headlines")

    for link in headlines:
        article_url = str(link.get("href", ""))
        text = link.get_text(strip=True)

        if not text or not article_url:
            continue

        # Normalize category
        cleaned_url = article_url.replace(
            "https://www.washingtonpost.com/", ""
        )

        path_parts = cleaned_url.split("/")
        category = path_parts[0] if len(path_parts) > 0 else ""

        # Clean headline quotes properly
        clean_text = text.replace('"', '')

        all_items.append({
            "Id": id_counter,
            "date": current_date.strftime("%d-%m-%Y"),
            "outlet": "WP",
            "type": category,
            "headline": f"\"{clean_text}\""
        })

        id_counter += 1

    current_date += timedelta(days=1)

# ----------------------------
# Create DataFrame
# ----------------------------

df = pd.DataFrame(all_items)

# Enforce column order
df = df[["Id", "date", "outlet", "type", "headline"]]

# ----------------------------
# Export CSV
# ----------------------------

df.to_csv("datasets/raw/wp_archive_raw.csv", index=False, encoding="utf-8")

print(f"\nTotal records collected: {len(df)}")

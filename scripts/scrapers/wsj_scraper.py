import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from datetime import datetime, timedelta
import time

# ----------------------------
# Configuration
# ----------------------------

START_DATE = datetime(2025, 12, 1)
END_DATE = datetime(2025, 12, 31)
BASE_URL = "https://www.wsj.com/news/archive/{year}/{month}/{day}"

# ----------------------------
# Selenium setup
# ----------------------------

options = Options()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--headless=new")  # Remove to see browser

driver = webdriver.Chrome(options=options)

# ----------------------------
# Scraping
# ----------------------------

all_items = []  # initialize once
id_counter = 1  # global ID counter across all days

current_date = START_DATE

while current_date <= END_DATE:
    url = BASE_URL.format(
        year=current_date.year,
        month=str(current_date.month).zfill(2),
        day=str(current_date.day).zfill(2)
    )

    print(f"Scraping {url}")
    driver.get(url)
    time.sleep(4)  # allow JS to render

    # Grab only real headlines
    headline_links = driver.find_elements(
        By.XPATH, '//a[@data-testid="flexcard-headline"]'
    )


    for link in headline_links:
        try:
            url = link.get_attribute("href")

            # Get headline from inner div explicitly
            headline_div = link.find_element(By.XPATH, './/div[contains(@class,"HeadlineTextBlock")]')
            text = headline_div.get_attribute("textContent").strip()

            if text and url:
                path_parts = url.replace("https://www.wsj.com/", "").split("/")
                category = path_parts[0] if len(path_parts) > 0 else ""

                clean_text = text.strip('"')

                all_items.append({
                    "Id": id_counter,
                    "date": current_date.strftime("%d-%m-%Y"),
                    "outlet": "WSJ",
                    "type": category,
                    "headline": f"\"{clean_text}\""
                })

                id_counter += 1

        except Exception:
            continue

    print(f"  → Collected {len(headline_links)} headlines for {current_date.strftime('%d-%m-%Y')}")
    current_date += timedelta(days=1)

driver.quit()

# ----------------------------
# Export to CSV
# ----------------------------

df = pd.DataFrame(all_items)
df = df[["Id", "date", "outlet", "type", "headline"]]
df.to_csv("datasets/raw/wsj_archive_raw.csv", index=False)

print(f"\nTotal records collected: {len(df)}")

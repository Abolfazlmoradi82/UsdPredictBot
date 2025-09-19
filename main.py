# UsdPredictBot
# Simple script to fetch current USD price in IRR from tgju.org (using HTML scraping)

import re
import requests
from bs4 import BeautifulSoup
from time import sleep

# URL of the USD price page
URL = "https://www.tgju.org/profile/price_dollar_rl"

# Headers to mimic a real browser (to avoid bot blocking)
HEADERS = {"User-Agent": "Mozilla/5.0"}

# Retry settings
MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds

def get_usd_price():
    """
    Fetch current USD price in IRR from tgju.org.
    Returns integer price or None if fetching fails.
        int: USD price in IRR, e.g., 4200000
        None: if fetching fails
    """
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            # 1. Download the webpage
            response = requests.get(URL, headers=HEADERS, timeout=10)
            response.raise_for_status()

            # 2. Parse HTML using BeautifulSoup
            soup = BeautifulSoup(response.text, "html.parser")

            # 3. Find the element containing USD price
            for span in soup.select('span.info-price'):
                txt = span.text.strip().replace(',','') # clean text
                if txt.isdigit():
                    price = int(txt)
                    if 900_000 < price < 1_100_000:     # Filter for realistic range
                        return price
           
            # If no suitable price found
            print("Warning: USD price not found in excepted range.")
            return None

        except requests.exceptions.RequestException as e:
            # Network-related errors
            print(f"Attempt {attempt}: Network error - {e}")
        except ValueError as e:
            # Conversion errors
            print(f"Attempt {attempt}: Value error - {e}")

        # Wait before retrying
        if attempt < MAX_RETRIES:
            sleep(RETRY_DELAY)

    print("Failed to fetch USD price after multiple attempts.")
    return None


# --- Script entry point ---
if __name__ == "__main__":
    price = get_usd_price()
    if price:
        print(f"Current USD price: {price:,} IRR")
    else:
        print("Failed to fetch price.")
import os
import requests
from bs4 import BeautifulSoup
import time
import re
from pathlib import Path

# Base URL of the website
BASE_URL = "https://www.coloringpages101.com"
START_URL = f"{BASE_URL}/Video-Games/Pokemon-coloring-pages/pg-"

# Target folder with the Pokémon subfolders
TARGET_DIR = Path(__file__).resolve().parent.parent / "last_dataset"

# Get all subfolder names from the target path
pokemon_folders = {folder for folder in os.listdir(TARGET_DIR) if os.path.isdir(os.path.join(TARGET_DIR, folder))}
print(f"{len(pokemon_folders)} Pokémon folders found.")

# Helper function: load and parse a page
def fetch_soup(url):
    response = requests.get(url)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")

# Helper function: load all PNGs from a detail page
def download_images(pokemon_name, detail_url):
    if pokemon_name not in pokemon_folders:
        print(f"Skipping {pokemon_name}: no folder present.")
        return

    folder_path = os.path.join(TARGET_DIR, pokemon_name)
    print(f"Loading images for {pokemon_name}")

    detail_soup = fetch_soup(detail_url)
    png_links = detail_soup.find_all('a', string="Download PNG")

    for idx, link in enumerate(png_links, start=1):
        img_url = BASE_URL + link.get('href')
        filename = os.path.join(folder_path, f"{idx}.png")

        if os.path.exists(filename):
            print(f"   Image {idx} already exists, skipping.")
            continue

        try:
            img_data = requests.get(img_url).content
            with open(filename, "wb") as f:
                f.write(img_data)
            print(f"   Saved: {filename}")
            time.sleep(1)  # small pause between downloads
        except Exception as e:
            print(f"   Error saving {filename}: {e}")

# Scraper logic
def scrape_pokemon_pages(max_pages=50):
    for page_num in range(1, max_pages + 1):
        page_url = START_URL + str(page_num)
        print(f"Loading index page {page_num}")
        soup = fetch_soup(page_url)

        links = soup.select('a[href*="/Pokemon-coloring-pages/"]')
        for link in links:
            href = link.get('href')
            if not href: continue

            # Extract Pokémon name from link text
            name_match = re.search(r"-([^-]+?)-Pokemon-coloring-page", href)
            if not name_match: continue

            pokemon_name = name_match.group(1).replace("-", " ").title()

            # Detect special cases: Galarian, Hisuian, etc.
            if "galarian" in href.lower():
                pokemon_name += " (Galarian)"
            if "hisuian" in href.lower():
                pokemon_name += " (Hisuian)"

            # Visit the detail page and download images
            detail_url = BASE_URL + href
            download_images(pokemon_name, detail_url)

if __name__ == "__main__":
    scrape_pokemon_pages(max_pages=50)  # adjust the number of pages as needed

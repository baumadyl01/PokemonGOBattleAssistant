import requests
import os
import json
import hashlib
import time
from pathlib import Path

# Determine the script's folder
script_dir = Path(__file__).resolve().parent

# Load Pokémon names (excluding Shadow forms)
json_path = script_dir / "pokemon_name_rank.json"
with open(json_path, "r", encoding="utf-8") as f:
    data = json.load(f)
    pokemon_names = [
        entry["name"]
        for entry in data
        if "shadow" not in entry["name"].lower()
    ]

# Storage location: compressed_dataset_pokemon_images_cleaned_v2
clear_folder = script_dir / "compressed_dataset_pokemon_images_cleaned_v2"
clear_folder.mkdir(parents=True, exist_ok=True)

sprite_sets = [
    "red-blue", "yellow", "silver", "bank", "go", "home", "x-y", "sun-moon",
    "sword-shield", "brilliant-diamond-shining-pearl", "legends-arceus",
    "scarlet-violet", "yellow", "black-white", "heartgold-soulsilver",
    "ultra-sun-ultra-moon"
]
variants = ["normal"]
base_url = "https://img.pokemondb.net/sprites/{set}/{variant}/{name}.png"
headers = {"User-Agent": "Mozilla/5.0"}

def format_name_for_url(name):
    """Format the Pokémon name to fit the URL"""
    return (
        name.lower()
        .replace("(", "")
        .replace(")", "")
        .replace(".", "")
        .replace("’", "")
        .replace("'", "")
        .replace("é", "e")
        .replace(" ", "-")
    )

def hash_url_to_filename(url):
    """Generate a filename from the SHA256 hash of the URL"""
    return hashlib.sha256(url.encode()).hexdigest() + ".png"

def download_sprite(name, sprite_set, variant):
    """Download the sprite and save it"""
    formatted_name = format_name_for_url(name)
    url = base_url.format(set=sprite_set, variant=variant, name=formatted_name)
    folder = clear_folder / name  # Storage location per Pokémon
    folder.mkdir(parents=True, exist_ok=True)
    filename = hash_url_to_filename(url)
    path = folder / filename

    try:
        r = requests.get(url, headers=headers, timeout=10)
        if r.status_code == 200:
            with open(path, "wb") as f:
                f.write(r.content)
            print(f"{name}: {sprite_set}/{variant} saved as {filename}")
        elif r.status_code == 404:
            print(f"{name}: {sprite_set}/{variant} not found (404)")
        else:
            print(f"{name}: HTTP {r.status_code} for {sprite_set}/{variant}")
    except requests.Timeout:
        print(f"Timeout for {name}: {sprite_set}/{variant}")
    except requests.RequestException as e:
        print(f"Error for {name}: {sprite_set}/{variant} -> {e}")

# Main logic
for idx, name in enumerate(pokemon_names, 1):
    print(f"\n[{idx}/{len(pokemon_names)}] Processing: {name}")
    for sprite_set in sprite_sets:
        for variant in variants:
            download_sprite(name, sprite_set, variant)
    # Short pause to avoid overloading the server
    time.sleep(0.2)
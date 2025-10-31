import requests
import json
import os
import time
from tqdm import tqdm

API_KEY = "60af643f6c300fe54e453942ed023ded"
BASE_URL = "https://api.themoviedb.org/3"
LANGUAGE = "fr-FR"
OUTPUT_DIR = "data"
MAX_PAGES = 500 
SLEEP_TIME = 0.25

if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

def get_genres():
    url = f"{BASE_URL}/genre/movie/list?api_key={API_KEY}&language={LANGUAGE}"
    r = requests.get(url)
    r.raise_for_status()
    data = r.json()
    return {g["id"]: g["name"] for g in data.get("genres", [])}

def save_to_json(data, filename):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def fetch_movies():
    genres_map = get_genres()
    all_movies = []
    total_downloaded = 0

    print(f"Téléchargement de films depuis TMDB (jusqu'à {MAX_PAGES*20} films)...")
    for page in tqdm(range(1, MAX_PAGES + 1)):
        url = f"{BASE_URL}/discover/movie?api_key={API_KEY}&language={LANGUAGE}&sort_by=popularity.desc&page={page}"
        r = requests.get(url)
        if r.status_code != 200:
            print(f"Erreur {r.status_code} sur la page {page}")
            continue

        data = r.json()
        results = data.get("results", [])
        if not results:
            break

        for m in results:
            movie = {
                "tmdb_id": m.get("id"),
                "title": m.get("title"),
                "overview": m.get("overview"),
                "release_date": m.get("release_date"),
                "year": m.get("release_date", "")[:4] if m.get("release_date") else None,
                "rating": m.get("vote_average"),
                "vote_count": m.get("vote_count"),
                "popularity": m.get("popularity"),
                "language": m.get("original_language"),
                "genres": [genres_map.get(gid) for gid in m.get("genre_ids", []) if gid in genres_map],
                "poster_path": m.get("poster_path")
            }
            all_movies.append(movie)
            total_downloaded += 1

        time.sleep(SLEEP_TIME)

    filename = os.path.join(OUTPUT_DIR, "movies_10000.json")
    save_to_json(all_movies, filename)
    print(f"\n {total_downloaded} films sauvegardés dans {filename}")

if __name__ == "__main__":
    fetch_movies()

import json
import os
from datetime import datetime

INPUT_FILE = "data/movies_10000.json"
OUTPUT_FILE = "data/movies_clean.json"

POSTER_BASE_URL = "https://image.tmdb.org/t/p/w500"

def load_data(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data, filename):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def clean_movies(movies):
    seen_ids = set()
    cleaned = []

    for m in movies:
        tmdb_id = m.get("tmdb_id")
        title = (m.get("title") or "").strip()

        if tmdb_id in seen_ids or not title:
            continue
        seen_ids.add(tmdb_id)

        overview = m.get("overview") or "Résumé indisponible"
        if overview.strip().lower() in ["", "je sias pas", "je sais pas"]:
            overview = "Résumé indisponible"

        lang = (m.get("language") or "").lower()
        if len(lang) != 2:
            lang = "xx"  

        date_str = m.get("release_date")
        try:
            release_date = datetime.strptime(date_str, "%Y-%m-%d").strftime("%Y-%m-%d") if date_str else None
        except:
            release_date = None

        rating = m.get("rating")
        try:
            rating = round(float(rating), 1)
        except:
            rating = None

        if not rating or rating <= 0 or rating > 10:
            continue 

        genres = []
        for g in (m.get("genres") or []):
            if isinstance(g, str):
                genres.append(g.capitalize())

        poster_path = m.get("poster_path")
        if poster_path:
            poster_url = f"{POSTER_BASE_URL}{poster_path}"
        else:
            poster_url = None

        year = None
        if release_date:
            year = int(release_date[:4])
            if year < 1920 or year > datetime.now().year:
                year = None
            if year and year < 1980:
                continue

        movie_clean = {
            "tmdb_id": tmdb_id,
            "title": title,
            "overview": overview,
            "release_date": release_date,
            "rating": rating,
            "vote_count": m.get("vote_count"),
            "popularity": m.get("popularity"),
            "language": lang,
            "genres": genres,
            "poster_url": poster_url
        }

        cleaned.append(movie_clean)

    return cleaned

def main():
    if not os.path.exists(INPUT_FILE):
        print(f" Fichier introuvable : {INPUT_FILE}")
        return

    print(f"Chargement de {INPUT_FILE} ...")
    data = load_data(INPUT_FILE)
    print(f"{len(data)} films chargés.")

    cleaned = clean_movies(data)
    print(f"{len(cleaned)} films après nettoyage.")

    save_data(cleaned, OUTPUT_FILE)
    print(f" Données nettoyées enregistrées dans {OUTPUT_FILE}")

if __name__ == "__main__":
    main()

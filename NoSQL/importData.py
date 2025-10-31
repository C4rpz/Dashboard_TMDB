from pymongo import MongoClient
import json

client = MongoClient("mongodb+srv://victormauget_db_user:8hbySSkBu59IQGVP@clustermovies.obl7tlo.mongodb.net/?appName=ClusterMovies")
db = client["filmsDB"]
collection = db["movies"]

with open("data/movies_clean.json", "r", encoding="utf-8") as f:
    movies = json.load(f)

collection.insert_many(movies)
print(f"{len(movies)} documents insérés dans MongoDB Atlas.")

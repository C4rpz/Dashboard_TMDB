from pymongo import MongoClient

client = MongoClient("mongodb+srv://victormauget_db_user:8hbySSkBu59IQGVP@clustermovies.obl7tlo.mongodb.net/?appName=ClusterMovies")
db = client["filmsDB"]
collection = db["movies"]

collection.create_index("title")
collection.create_index("genres")
collection.create_index("year")
collection.create_index("rating")
collection.create_index("popularity")

print(" Index créés avec succès sur ta base existante.")

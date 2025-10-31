from pymongo import MongoClient

client = MongoClient("mongodb+srv://victormauget_db_user:8hbySSkBu59IQGVP@clustermovies.obl7tlo.mongodb.net/?appName=ClusterMovies")
db = client["filmsDB"]
collection = db["movies"]

result = collection.update_many(
    { "release_date": { "$type": "string", "$regex": "^[0-9]{4}-" } },
    [
        {
            "$set": {
                "release_date": { "$substr": ["$release_date", 0, 4] } 
            }
        }
    ]
)

print(f" {result.modified_count} documents mis à jour (release_date → année uniquement).")

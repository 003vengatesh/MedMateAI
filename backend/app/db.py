from pymongo import MongoClient
import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb+srv://vengat:<db_password>@aidevops.0dq4yzr.mongodb.net/?retryWrites=true&w=majority&appName=AIDevOps")
client = MongoClient(MONGO_URI)

db = client['AIDevOps']
users_collection = db["users"]
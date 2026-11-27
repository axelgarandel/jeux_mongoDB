#récupérer la database
import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
client = MongoClient(os.getenv("MONGO_URL", "mongodb://localhost:27017"))
db = client["game_db"]
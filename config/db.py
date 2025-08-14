from pymongo import MongoClient
from dotenv import load_dotenv
import os

# to load env variables
load_dotenv()

MONGO_URI = os.getenv('MONGO_URI')
conn = MongoClient(MONGO_URI)


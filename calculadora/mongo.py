import os

from pymongo import MongoClient

client = MongoClient(
    os.environ["MONGODB_URI"],
    serverSelectionTimeoutMS=5000,
    tz_aware=True,
)

resultados = client["despliegue_render"]["resultados"]
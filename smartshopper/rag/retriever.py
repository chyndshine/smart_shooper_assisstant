"""Bagian RETRIEVAL dari RAG: mencari dokumen paling relevan di MongoDB Atlas.

Alur: pertanyaan user -> embedding -> $vectorSearch -> dokumen teratas.
"""
import os

from pymongo import MongoClient

from .. import config
from .embeddings import embed_text

_collection = None


def get_collection():
    """Membuka koneksi ke collection MongoDB sekali saja."""
    global _collection
    if _collection is None:
        client = MongoClient(os.environ["MONGODB_URI"])
        _collection = client[config.DB_NAME][config.COLLECTION]
    return _collection


def retrieve(query: str, top_k: int = 4) -> list[dict]:
    """Mengembalikan top_k dokumen yang paling mirip dengan query.

    Memakai aggregation pipeline $vectorSearch milik MongoDB Atlas.
    Field "score" menunjukkan seberapa mirip (semakin tinggi semakin relevan).
    """
    query_vector = embed_text(query, task_type="RETRIEVAL_QUERY")

    pipeline = [
        {
            "$vectorSearch": {
                "index": config.INDEX_NAME,
                "path": "embedding",
                "queryVector": query_vector,
                "numCandidates": 100,
                "limit": top_k,
            }
        },
        {
            "$project": {
                "_id": 0,
                "category": 1,
                "question": 1,
                "answer": 1,
                "score": {"$meta": "vectorSearchScore"},
            }
        },
    ]
    return list(get_collection().aggregate(pipeline))

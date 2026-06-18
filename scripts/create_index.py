"""Membuat MongoDB Vector Search index secara otomatis.

Jalankan dari folder root project SETELAH store_data:
    python -m scripts.create_index

Index ini wajib agar $vectorSearch bisa bekerja. Jika gagal di free tier,
buat manual lewat Atlas UI memakai definisi JSON yang dicetak di akhir.
"""
import json

from pymongo.operations import SearchIndexModel

from smartshopper import config
from smartshopper.rag.retriever import get_collection

INDEX_DEFINITION = {
    "fields": [
        {
            "type": "vector",
            "path": "embedding",
            "numDimensions": config.EMBED_DIM,
            "similarity": "cosine",
        },
        {"type": "filter", "path": "category"},
    ]
}


def main() -> None:
    config.require_env()
    collection = get_collection()

    try:
        index = SearchIndexModel(
            definition=INDEX_DEFINITION,
            name=config.INDEX_NAME,
            type="vectorSearch",
        )
        collection.create_search_index(model=index)
        print(
            f"Permintaan pembuatan index '{config.INDEX_NAME}' terkirim. "
            "Tunggu 1-2 menit sampai status ACTIVE di Atlas, lalu coba agent."
        )
    except Exception as exc:  # noqa: BLE001
        print(f"Gagal membuat index otomatis: {exc}\n")
        print("Buat manual di Atlas UI (Atlas Search > Create Index > JSON Editor):")
        print(f"  Nama index : {config.INDEX_NAME}")
        print(f"  Collection : {config.DB_NAME}.{config.COLLECTION}")
        print("  Definisi JSON:")
        print(json.dumps(INDEX_DEFINITION, indent=2))


if __name__ == "__main__":
    main()

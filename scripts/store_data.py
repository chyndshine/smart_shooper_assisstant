"""Langkah STORING: memasukkan dataset Common Information ke MongoDB Atlas.

Jalankan dari folder root project:
    python -m scripts.store_data

Strategi penyimpanan:
- Satu dokumen MongoDB = satu entri FAQ (category, question, answer).
- Saat disimpan, kita tambahkan field 'embedding' (vektor 768 dimensi) hasil
  dari gabungan category+question+answer. Vektor inilah yang dicari saat RAG.
- Menyimpan teks asli DAN embedding dalam satu dokumen membuat data operasional
  dan data vektor berada di satu tempat (tidak perlu database terpisah).
"""
import json
from pathlib import Path

from smartshopper import config
from smartshopper.rag.embeddings import embed_text
from smartshopper.rag.retriever import get_collection

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "common_information.json"


def main() -> None:
    config.require_env()

    documents = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    collection = get_collection()

    # Muat ulang dari awal agar tidak ada duplikat saat dijalankan berkali-kali.
    collection.delete_many({})

    to_insert = []
    for doc in documents:
        text = f"{doc['category']}. {doc['question']} {doc['answer']}"
        doc["embedding"] = embed_text(text, task_type="RETRIEVAL_DOCUMENT")
        to_insert.append(doc)
        print(f"  embedded: {doc['question']}")

    collection.insert_many(to_insert)
    print(
        f"\nSelesai. {len(to_insert)} dokumen tersimpan di "
        f"{config.DB_NAME}.{config.COLLECTION}."
    )
    print("Langkah berikutnya: buat vector index (python -m scripts.create_index).")


if __name__ == "__main__":
    main()

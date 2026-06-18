"""Konfigurasi terpusat untuk seluruh project.

Mengimpor modul ini otomatis memuat variabel dari file .env sehingga
GOOGLE_API_KEY dan MONGODB_URI tersedia di environment.
"""
import os
from dotenv import load_dotenv

load_dotenv()

# --- MongoDB ---
MONGODB_URI = os.environ.get("MONGODB_URI", "")
DB_NAME = "smartshopper"
COLLECTION = "common_information"
INDEX_NAME = "vector_index"

# --- Model Gemini ---
# Embedding: mengubah teks menjadi vektor untuk vector search.
EMBED_MODEL = "gemini-embedding-001"
EMBED_DIM = 768  # dimensi vektor; harus sama dengan definisi index di Atlas.

# Generation: dipakai agent dan langkah "generate" pada RAG.
GEN_MODEL = "gemini-2.5-flash"


def require_env() -> None:
    """Memberi pesan jelas bila kredensial belum diisi."""
    missing = [k for k in ("GOOGLE_API_KEY", "MONGODB_URI") if not os.environ.get(k)]
    if missing:
        raise RuntimeError(
            f"Variabel berikut belum diisi di .env: {', '.join(missing)}. "
            "Salin .env.example menjadi .env lalu isi nilainya."
        )

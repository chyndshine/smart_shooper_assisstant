"""Membuat vector embedding dari teks menggunakan Gemini.

Embedding adalah representasi numerik (vektor) dari makna sebuah teks.
Teks dengan makna mirip akan menghasilkan vektor yang berdekatan, dan inilah
dasar dari vector search / RAG.
"""
import math
import os

from google import genai
from google.genai import types

from .. import config

_client = None


def _get_client() -> genai.Client:
    """Membuat client Gemini sekali saja (lazy singleton)."""
    global _client
    if _client is None:
        _client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
    return _client


def _l2_normalize(vec: list[float]) -> list[float]:
    """Menormalkan panjang vektor menjadi 1.

    Untuk dimensi < 3072, Gemini menyarankan normalisasi manual agar
    perhitungan cosine similarity di MongoDB akurat.
    """
    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [v / norm for v in vec]


def embed_text(text: str, task_type: str = "RETRIEVAL_DOCUMENT") -> list[float]:
    """Mengubah satu teks menjadi vektor embedding ukuran EMBED_DIM.

    Args:
        text: teks yang akan di-embed.
        task_type: "RETRIEVAL_DOCUMENT" untuk data yang disimpan,
            "RETRIEVAL_QUERY" untuk pertanyaan user. Memberi tahu model
            konteks pemakaian agar hasil pencarian lebih akurat.
    """
    client = _get_client()
    response = client.models.embed_content(
        model=config.EMBED_MODEL,
        contents=text,
        config=types.EmbedContentConfig(
            task_type=task_type,
            output_dimensionality=config.EMBED_DIM,
        ),
    )
    return _l2_normalize(response.embeddings[0].values)

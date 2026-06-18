"""Tool Common Information: menjawab pertanyaan umum jual-beli dengan RAG.

Ini adalah inti assignment. Fungsi di bawah dipakai ADK sebagai FunctionTool.
Docstring fungsi SANGAT penting karena dibaca oleh AI Agent untuk memutuskan
kapan tool ini dipanggil (routing).
"""
import os

from google import genai

from .. import config
from ..rag.retriever import retrieve


def common_information(query: str) -> dict:
    """Menjawab pertanyaan UMUM seputar proses jual-beli di toko online.

    Gunakan tool ini untuk pertanyaan tentang kebijakan dan prosedur seperti:
    pengiriman, ongkos kirim, pelacakan paket, cara pembelian, metode
    pembayaran, refund (pengembalian dana), retur/penukaran barang, garansi,
    akun, dan voucher/promo.

    JANGAN gunakan tool ini untuk meminta rekomendasi produk tertentu.

    Args:
        query: Pertanyaan user dalam bahasa natural,
            mis. "berapa lama proses refund?".

    Returns:
        dict berisi:
        - answer: jawaban kontekstual berdasarkan dokumen yang tersimpan.
        - sources: daftar pertanyaan dokumen yang dijadikan rujukan.
    """
    # 1) RETRIEVAL — ambil dokumen relevan dari MongoDB Atlas.
    docs = retrieve(query, top_k=4)
    if not docs:
        return {
            "answer": "Maaf, saya belum punya informasi mengenai hal tersebut.",
            "sources": [],
        }

    # 2) Susun konteks dari dokumen yang ditemukan.
    context = "\n".join(
        f"- [{d['category']}] {d['question']} => {d['answer']}" for d in docs
    )

    # 3) GENERATION — minta Gemini menyusun jawaban HANYA dari konteks.
    prompt = (
        "Kamu adalah asisten customer service e-commerce yang ramah dan ringkas. "
        "Jawab pertanyaan user HANYA berdasarkan konteks di bawah. "
        "Jika konteks tidak memuat jawabannya, katakan kamu belum memiliki "
        "informasinya. Jangan mengarang.\n\n"
        f"Konteks:\n{context}\n\n"
        f"Pertanyaan: {query}\n\n"
        "Jawaban (bahasa Indonesia, maksimal 3 kalimat):"
    )

    client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
    response = client.models.generate_content(model=config.GEN_MODEL, contents=prompt)

    return {
        "answer": response.text.strip(),
        "sources": [d["question"] for d in docs],
    }

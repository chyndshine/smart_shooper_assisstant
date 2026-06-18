"""Tool Product Recommendation (versi sederhana / placeholder).

Jika kamu sudah punya tool Product Recommendation dari assignment sebelumnya,
ganti isi fungsi ini dengan milikmu. Yang penting nama fungsi dan docstring
tetap deskriptif agar AI Agent dapat melakukan routing dengan benar.
"""

# Katalog demo. Pada implementasi nyata, ambil dari database/API produk.
_CATALOG = [
    {"name": "Sepatu Lari Velocity", "category": "olahraga", "price": 459000},
    {"name": "Headphone Bass Pro", "category": "elektronik", "price": 329000},
    {"name": "Tas Ransel Daypack 20L", "category": "tas", "price": 215000},
    {"name": "Botol Minum Stainless 1L", "category": "olahraga", "price": 89000},
    {"name": "Keyboard Mekanik RGB", "category": "elektronik", "price": 525000},
]


def product_recommendation(query: str) -> dict:
    """Memberikan rekomendasi produk dari katalog toko.

    Gunakan tool ini ketika user mencari atau meminta saran PRODUK tertentu,
    mis. "rekomendasi sepatu lari", "headphone murah", "produk elektronik apa
    yang bagus". JANGAN gunakan untuk pertanyaan kebijakan/proses jual-beli.

    Args:
        query: Permintaan produk dari user.

    Returns:
        dict berisi daftar produk yang relevan beserta harganya.
    """
    q = query.lower()
    matches = [
        p for p in _CATALOG
        if p["category"] in q or any(w in p["name"].lower() for w in q.split())
    ]
    products = matches or _CATALOG[:3]  # fallback: tampilkan beberapa produk populer
    return {
        "products": [
            {"name": p["name"], "price_idr": p["price"]} for p in products
        ]
    }

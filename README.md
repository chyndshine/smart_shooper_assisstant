# SmartShopper Assistant — AI Agent dengan Tool Common Information (RAG)

AI Agent berbasis **Google ADK** yang melakukan *routing* otomatis antara dua tool:
- **Product Recommendation** — untuk pertanyaan produk.
- **Common Information** — untuk pertanyaan umum jual-beli (pengiriman, pembelian,
  pembayaran, refund, retur, dll) menggunakan **RAG** dengan data di **MongoDB Atlas**.

## Struktur Project

```
smartshopper-assistant/
├── data/
│   └── common_information.json      # dataset Common Information (Langkah 2)
├── scripts/
│   ├── store_data.py                # simpan data + embedding ke Atlas (Langkah 3)
│   └── create_index.py              # buat vector search index
├── smartshopper/
│   ├── agent.py                     # root_agent + prompt routing (Langkah 6)
│   ├── config.py                    # konfigurasi & konstanta
│   ├── rag/
│   │   ├── embeddings.py            # teks -> vektor (Gemini)
│   │   └── retriever.py             # vector search di MongoDB (Langkah 5)
│   └── tools/
│       ├── common_information.py    # tool RAG: retrieve + generate (Langkah 4)
│       └── product_recommendation.py
├── .env.example
└── requirements.txt
```

## Persiapan (lakukan sekali)

### 1. Ambil Gemini API key
Buka https://aistudio.google.com/apikey → buat API key → simpan.

### 2. Buat cluster MongoDB Atlas (gratis)
1. Daftar di https://www.mongodb.com/cloud/atlas → buat **cluster M0 (Free)**.
2. **Database Access**: buat user database (username + password).
3. **Network Access**: tambahkan IP `0.0.0.0/0` (akses dari mana saja, untuk latihan).
4. **Connect → Drivers → Python**: salin *connection string*
   (`mongodb+srv://...`). Ganti `<password>` dengan password user kamu.

### 3. Isi file `.env`
Salin `.env.example` menjadi `.env`, lalu isi `GOOGLE_API_KEY` dan `MONGODB_URI`.

### 4. Install dependency
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Menjalankan

### Langkah A — Simpan data ke Atlas
```bash
python -m scripts.store_data
```
Membaca `data/common_information.json`, membuat embedding tiap dokumen, lalu
menyimpannya ke koleksi `smartshopper.common_information`.
(Buka **DBeaver** atau Atlas UI untuk melihat dokumen yang masuk.)

### Langkah B — Buat vector index
```bash
python -m scripts.create_index
```
Jika gagal di free tier, script akan mencetak definisi JSON untuk dibuat manual
lewat **Atlas Search → Create Search Index → JSON Editor**. Tunggu status `ACTIVE`.

### Langkah C — Jalankan agent
```bash
adk web
```
Buka http://localhost:8000, pilih `smartshopper`, lalu uji dengan pertanyaan:
- "berapa lama proses refund?"            → tool **Common Information**
- "rekomendasi headphone dong"            → tool **Product Recommendation**
- "kurir apa saja yang tersedia?"         → tool **Common Information**

## Pengujian (Langkah 7)
Coba beragam pertanyaan dan pastikan agent memilih tool yang tepat. Di panel
`adk web` kamu bisa melihat tool mana yang dipanggil pada tiap pertanyaan —
gunakan ini sebagai bukti routing untuk laporan.

## Catatan
- Punya tool Product Recommendation dari tugas sebelumnya? Ganti isi
  `smartshopper/tools/product_recommendation.py` dengan milikmu.
- Jangan pernah commit file `.env` (sudah masuk `.gitignore`).

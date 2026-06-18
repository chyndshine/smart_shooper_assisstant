"""AI Agent SmartShopper: menggabungkan dua tool dengan routing otomatis.

ADK secara otomatis membungkus fungsi Python menjadi FunctionTool. Model akan
membaca docstring tiap tool + instruction di bawah untuk memutuskan tool mana
yang dipanggil pada tiap pertanyaan user.
"""
from google.adk.agents import Agent

from . import config
from .tools.common_information import common_information
from .tools.product_recommendation import product_recommendation

INSTRUCTION = """
Kamu adalah SmartShopper, asisten belanja untuk sebuah toko online.
Tugasmu memilih tool yang tepat lalu menjawab user dengan ramah dan jelas.

Aturan routing:
1. Jika user meminta saran atau mencari PRODUK (mis. sepatu, headphone,
   rekomendasi barang), panggil tool `product_recommendation`.
2. Jika user bertanya tentang PROSES atau KEBIJAKAN jual-beli (pengiriman,
   ongkir, pelacakan, cara beli, pembayaran, refund, retur, garansi, akun,
   voucher), panggil tool `common_information`.
3. Jika pertanyaan tidak jelas, tanyakan dulu maksud user secara singkat.

Selalu jawab dalam bahasa Indonesia. Untuk jawaban dari `common_information`,
sampaikan isi field 'answer' secara natural. Untuk `product_recommendation`,
sebutkan nama produk beserta harganya dalam format yang rapi.
""".strip()

root_agent = Agent(
    name="smartshopper_assistant",
    model=config.GEN_MODEL,
    description="Asisten belanja yang memberi rekomendasi produk dan menjawab pertanyaan umum jual-beli.",
    instruction=INSTRUCTION,
    tools=[product_recommendation, common_information],
)

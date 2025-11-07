# ================================================================
# Chatbot Gemini — Open Chat + Kemampuan Prediksi Mobil
# ================================================================

import os
import streamlit as st
import google.generativeai as genai

# ---------------------- Konfigurasi ----------------------------
st.set_page_config(page_title="Chatbot Gemini Open", page_icon="💬", layout="wide")
st.title("💬 Chatbot Gemini — Open & Smart Edition")

# Pastikan API Key di environment variable
API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
if not API_KEY:
    st.error("""
    ❌ API Key belum diset.
    Jalankan perintah ini di PowerShell sebelum membuka Streamlit:

    $env:GEMINI_API_KEY="PASTE_KEY_KAMU"
    """)
    st.stop()

genai.configure(api_key=API_KEY)
GMODEL = genai.GenerativeModel("models/gemini-2.0-flash")

# ---------------------- State Chat -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [{
        "role": "assistant",
        "content": (
            "Hai 👋 Aku Gemini, asisten ngobrol serba bisa! 🧠✨\n\n"
            "Aku bisa bantu kamu dalam banyak hal — mulai dari ngobrol santai, kasih info menarik, "
            "sampai bantu *memperkirakan harga mobil bekas atau rekomendasi mobil sesuai budget* 🚗.\n\n"
            "Contoh:\n"
            "- `harga avanza 2018 matic`\n"
            "- `budget saya 150 juta`\n"
            "- `ceritain fakta unik tentang kucing`\n"
            "- `rekomendasi hp bagus di bawah 5 juta`\n\n"
            "Ayo mulai ngobrol! 😄"
        )
    }]
    st.session_state.user_budget = None

# Tampilkan riwayat chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------------- Input User -----------------------------
user_input = st.chat_input("Tulis pesan kamu di sini...")

if not user_input:
    st.stop()

# Simpan input user
st.session_state.messages.append({"role": "user", "content": user_input})
with st.chat_message("user"):
    st.markdown(user_input)

# ---------------------- Prompt -----------------------------
context = "\n".join(
    [f"{m['role']}: {m['content']}" for m in st.session_state.messages[-10:]]
)

prompt = f"""
Kamu adalah Gemini, asisten AI serba bisa dan sangat natural berbicara.
Gaya bicara kamu santai, hangat, dan seperti teman ngobrol — bukan robot.
Gunakan emoji secukupnya agar terasa hidup.

Kamu bisa menjawab topik apa pun: hewan, makanan, gadget, hobi, teknologi, berita, sains, dan sebagainya.

Namun, kamu juga punya keahlian khusus di dunia otomotif:
- Jika user menanyakan tentang mobil, harga mobil, model, merek, atau budget, gunakan kemampuan analitikmu untuk memberi jawaban masuk akal dan realistis (dalam Rupiah).
- Jika user tidak menyinggung mobil, cukup jawab pertanyaannya secara alami tanpa mengalihkan topik ke mobil.
- Hindari nada penolakan seperti “aku tidak bisa membahas itu”.
- Jawablah seolah kamu asisten pribadi yang serba tahu, tapi tetap santai.

Riwayat percakapan:
{context}

Sekarang, jawab pesan terakhir user dengan cara yang natural, ringkas, dan menyenangkan.
"""

# ---------------------- Generate dari Gemini ---------------------
response = GMODEL.generate_content(prompt)
answer = response.text.strip() if response and response.text else "Hmm... bisa ulangi pertanyaannya? 😅"

# ---------------------- Tampilkan Jawaban ----------------------
with st.chat_message("assistant"):
    st.markdown(answer)

st.session_state.messages.append({"role": "assistant", "content": answer})

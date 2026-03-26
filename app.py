import streamlit as st

st.set_page_config(
    page_title="Beranda",
    page_icon="🏠",
    layout="wide"
)

st.title("🧠 Aplikasi Prediksi Risiko Depresi Mahasiswa")

st.markdown("""
Halo... 👋  
Selamat datang di aplikasi **Prediksi Risiko Depresi Mahasiswa**.

Aplikasi ini dikembangkan sebagai **alat bantu skrining awal**
untuk membantu mahasiswa mengenali potensi risiko depresi mahasiswa
berdasarkan kondisi yang dirasakan dalam kehidupan sehari-hari.

Permasalahan kesehatan mental khususnya depresi merupakan
salah satu isu yang cukup banyak dialami oleh mahasiswa,
namun masih banyak mahasiswa yang belum menyadari
atau mengabaikan gejala awal yang muncul.
Melalui pendekatan berbasis **machine learning** dan
kuesioner **Self Reporting Questionnaire-29 (SRQ-29)**,
aplikasi ini diharapkan dapat membantu memberikan gambaran awal
mengenai kondisi kesehatan mental mahasiswa.
""")

st.markdown("### 💡 Cara Menggunakan Aplikasi")

st.markdown("""
1. Pilih menu **Prediksi** pada sidebar atau klik tombol "Mulai Prediksi Depresi" dibawah.
2. Lengkapi data diri mahasiswa yang tersedia
3. Jawab pertanyaan kuesioner SRQ-29 dengan jujur sesuai kondisi kamu.
4. Sistem akan menampilkan hasil prediksi risiko depresi
   beserta rekomendasi yang sesuai.
""")

st.markdown("### 🎯 Tujuan Aplikasi")

st.markdown("""
Aplikasi ini ditujukan untuk membantu mahasiswa dalam melakukan 
deteksi awal risiko depresi pada mahasiswa serta meningkatkan 
kesadaran terhadap kesehatan mental melalui pendekatan berbasis 
kuesioner dan machine learning.
""")

st.info("Silakan pilih menu **Prediksi Depresi** di sebelah kiri untuk memulai atau klik tombol **Mulai Prediksi Depresi** dibawah.")

st.markdown("### 🚀 Mulai Prediksi")

if st.button("Mulai Prediksi Depresi"):
    st.switch_page("pages/Prediksi_Depresi.py")


st.caption(
    "⚠️ Sistem ini hanya digunakan sebagai alat bantu prediksi depresi berbasis machine learning "
    "dan tidak menggantikan diagnosis profesional oleh tenaga kesehatan mental."
)
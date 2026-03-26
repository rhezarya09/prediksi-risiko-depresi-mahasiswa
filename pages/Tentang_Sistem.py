import streamlit as st

st.set_page_config(
    page_title="Tentang Sistem",
    page_icon="ℹ️",
    layout="wide"
)

st.title("ℹ️ Tentang Sistem")

st.subheader("📌 Latar Belakang Sistem")

st.write("""
Depresi merupakan salah satu permasalahan kesehatan mental yang cukup sering
dialami oleh mahasiswa, namun masih banyak mahasiswa yang belum menyadari
atau mengabaikan gejala awal yang muncul. Oleh karena itu, diperlukan sebuah 
sistem yang dapat membantu mahasiswa melakukan skrining awal risiko depresi 
secara mandiri dan mudah diakses.

Sistem ini dikembangkan untuk membantu **prediksi awal risiko depresi**
berdasarkan kuesioner **Self Reporting Questionnaire-29 (SRQ-29)**.
""")

st.subheader("⚙️ Metodologi Sistem")

st.markdown("""
Tahapan utama yang digunakan dalam sistem ini meliputi:
1. Pengumpulan data menggunakan kuesioner **SRQ-29**
2. Pra-pemrosesan data dan normalisasi fitur
3. Reduksi dimensi menggunakan **Principal Component Analysis (PCA)**
4. Klasifikasi risiko depresi menggunakan algoritma **Logistic Regression**
5. Penyajian hasil prediksi dan rekomendasi melalui sistem berbasis web
""")

st.subheader("📊 Informasi Model Sistem")
st.markdown("""
Pada pembuatan sistem ini, model dilatih menggunakan data berikut:
""")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Jumlah Dataset Latih", "486 Responden")

with col2:
    st.metric("Model Klasifikasi", "Logistic Regression")

with col3:
    st.metric("Reduksi Dimensi", "PCA (80% Variansi)")

st.subheader("⚠️ Batasan Sistem")

st.markdown("""
Beberapa batasan dalam pengembangan sistem ini antara lain:
- Sistem hanya menghasilkan klasifikasi biner risiko depresi.
- Sistem tidak menampilkan tingkat keparahan depresi.
- Rekomendasi yang diberikan bersifat umum dan berdasarkan jawaban pengguna.
- Hasil prediksi tidak dimaksudkan sebagai diagnosis medis.
""")

st.caption(
    "⚠️ Sistem ini hanya digunakan sebagai alat bantu prediksi depresi berbasis machine learning "
    "dan tidak menggantikan diagnosis profesional oleh tenaga kesehatan mental."
)
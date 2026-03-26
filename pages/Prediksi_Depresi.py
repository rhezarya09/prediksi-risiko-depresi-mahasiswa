import streamlit as st
import joblib
import numpy as np
import pandas as pd

# Judul
st.set_page_config(
    page_title="Prediksi Risiko Depresi",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Halaman Prediksi Risiko Depresi")
st.write(
    "Silakan isi dan lengkapi data berikut untuk mengetahui hasil prediksi risiko depresi Anda."
)

st.markdown("---")

# LOAD MODEL
try:
    scaler = joblib.load("models/scaler.pkl")
    pca = joblib.load("models/pca.pkl")
    model = joblib.load("models/model_logistic_regression.pkl")
except Exception as e:
    st.error("Terjadi kesalahan saat memuat sistem.")
    st.stop()

# DATA DEMOGRAFI MAHASISWA
st.subheader("📝 Data Mahasiswa")
st.write(
    "Silakan lengkapi data diri mahasiswa berikut sebelum mengisi kuesioner SRQ-29."
)

col1, col2 = st.columns(2)

with col1:
    nama = st.text_input("Nama Lengkap")
    gender = st.selectbox(
        "Jenis Kelamin",
        options=[0, 1],
        format_func=lambda x: "Perempuan" if x == 0 else "Laki-laki"
    )
    usia = st.number_input("Usia", min_value=18, max_value=40, value=18)

with col2:
    perguruan_tinggi = st.text_input("Perguruan Tinggi")
    program_studi = st.text_input("Program Studi")
    semester = st.number_input("Semester", min_value=1, max_value=14, value=1)

ipk = st.number_input("IPK", min_value=0.0, max_value=4.0, value=3.5, step=0.01)

# KUESIONER SRQ29
st.markdown("---")
st.subheader("📋 Kuesioner SRQ-29")
st.write(
    "Berikut adalah beberapa pertanyaan terkait kondisi yang Anda rasakan "
    "selama **30 hari terakhir**. Silakan jawab pertanyaan berikut dengan jujur."
)

srq_questions = [
    "Apakah Anda sering merasa sakit kepala?",
    "Apakah Anda kehilangan nafsu makan?	",
    "Apakah tidur Anda tidak nyenyak?",
    "Apakah anda mudah merasa takut?",
    "Apakah Anda merasa cemas, tegang, atau khawatir?",
    "Apakah tangan Anda gemetar?",
    "Apakah Anda mengalami gangguan pencernaan?",
    "Apakah Anda merasa sulit berpikir jernih?",
    "Apakah Anda merasa tidak bahagia?",
    "Apakah Anda lebih sering menangis?",
    "Apakah Anda merasa sulit untuk menikmati aktivitas sehari-hari?",
    "Apakah Anda mengalami kesulitan untuk mengambil keputusan?",
    "Apakah aktivitas/tugas sehari-hari anda terbengkalai?",
    "Apakah Anda merasa tidak mampu berperan dalam kehidupan ini?",
    "Apakah Anda kehilangan minat terhadap banyak hal?",
    "Apakah Anda merasa tidak berharga?",
    "Apakah Anda mempunyai pikiran untuk mengakhiri hidup anda?",
    "Apakah Anda merasa lelah sepanjang waktu?",
    "Apakah Anda merasa tidak enak di perut?",
    "Apakah Anda mudah lelah?",
    "Apakah Anda minum alkohol lebih banyak dari biasanya atau apakah anda menggunakan narkoba?",
    "Apakah anda yakin bahwa seseorang mencoba mencelakai anda dengan cara tertentu?",
    "Apakah ada yang mengganggu atau hal yang tidak biasa dalam pikiran anda?",
    "Apakah anda pernah mendengar suara tanpa tahu sumbernya atau yang orang lain tidak dapat mendengar?",
    "Apakah anda mengalami mimpi yang mengganggu tentang suatu bencana/musibah atau adakah saat-saat anda seolah mengalami kembali kejadian bencana itu?",
    "Apakah anda menghindari kegiatan, tempat, orang atau pikiran yang mengingatkan anda akan bencana tersebut?",
    "Apakah minat anda terhadap teman dan kegiatan anda yang biasa anda lakukan berkurang?",
    "Apakah anda merasa sangat terganggu jika berada dalam situasi yang mengingatkan anda akan bencana atau jika anda berpikir tentang bencana itu?",
    "Apakah anda kesulitan memahami atau mengekspresikan perasaan anda?"
]

srq_answers = []

with st.form("form_srq"):
    for i, question in enumerate(srq_questions):
        answer = st.radio(
            question,
            options=["Tidak", "Ya"],
            horizontal=True,
            key=f"srq_{i}"
        )
        srq_answers.append(1 if answer == "Ya" else 0)

    submit = st.form_submit_button("🔍 Prediksi Risiko Depresi")

# REKOMENDASI SISTEM
srq_recommendations = {
    1: "Perbanyak istirahat, minum air putih yang cukup, dan lakukan relaksasi ringan.",
    2: "Cobalah makan teratur dengan porsi kecil namun sering, dan perhatikan asupan bergizi.",
    3: "Atur jadwal tidur yang konsisten, kurangi penggunaan gawai sebelum tidur.",
    4: "Latih teknik pernapasan dalam dan cari lingkungan yang membuat Anda merasa aman.",
    5: "Luangkan waktu untuk relaksasi, seperti meditasi singkat atau aktivitas menenangkan.",
    6: "Cobalah peregangan ringan dan latihan pernapasan untuk mengurangi ketegangan.",
    7: "Perhatikan pola makan dan hindari makanan yang memicu gangguan pencernaan.",
    8: "Beri jeda saat beraktivitas dan lakukan latihan fokus sederhana.",
    9: "Cobalah menuliskan perasaan Anda dan berbagi cerita dengan orang terpercaya.",
    10: "Ekspresikan emosi dengan cara sehat, seperti menulis atau berbicara dengan orang terdekat.",
    11: "Mulailah dari aktivitas kecil yang menyenangkan dan tingkatkan secara bertahap.",
    12: "Buat daftar prioritas sederhana untuk membantu pengambilan keputusan.",
    13: "Susun jadwal harian yang realistis dan selesaikan tugas satu per satu.",
    14: "Ingat kembali peran dan kontribusi positif yang pernah Anda lakukan.",
    15: "Cobalah aktivitas baru yang ringan untuk memunculkan kembali minat.",
    16: "Latih afirmasi positif dan hindari membandingkan diri dengan orang lain.",
    17: "Segera cari bantuan profesional atau hubungi layanan konseling/dukungan terdekat.",
    18: "Atur waktu istirahat yang cukup dan hindari aktivitas berlebihan.",
    19: "Perhatikan pola makan dan kelola stres yang dapat memengaruhi pencernaan.",
    20: "Seimbangkan aktivitas dan istirahat, serta jaga kualitas tidur.",
    21: "Pertimbangkan untuk mengurangi konsumsi alkohol/narkoba dan cari dukungan profesional.",
    22: "Bicarakan pengalaman ini dengan tenaga profesional untuk mendapatkan bantuan tepat.",
    23: "Catat hal-hal yang mengganggu pikiran dan diskusikan dengan konselor.",
    24: "Segera konsultasikan dengan tenaga kesehatan mental untuk evaluasi lebih lanjut.",
    25: "Lakukan teknik grounding dan pertimbangkan konseling trauma.",
    26: "Mulailah perlahan menghadapi pemicu dengan pendampingan profesional.",
    27: "Coba kembali berinteraksi secara bertahap dengan teman atau kegiatan ringan.",
    28: "Latih teknik relaksasi saat menghadapi pemicu dan cari dukungan profesional.",
    29: "Latih komunikasi emosi secara bertahap, misalnya melalui menulis atau konseling."
}

if submit:
    # Validasi Input
    errors = []
    if nama.strip() == "":
        errors.append("Nama Lengkap wajib diisi.")
    if perguruan_tinggi.strip() == "":
        errors.append("Perguruan Tinggi wajib diisi.")
    if program_studi.strip() == "":
        errors.append("Program Studi wajib diisi.")
    if usia <= 0:
        errors.append("Usia harus diisi dengan benar.")
    if semester <= 0:
        errors.append("Semester harus diisi dengan benar.")
    if ipk <= 0:
        errors.append("IPK harus diisi dengan benar.")
    if errors:
        st.warning("⚠️ Mohon lengkapi data berikut sebelum melakukan prediksi:")
        for err in errors:
            st.write(f"- {err}")
        st.stop()

    # Gabungkan Fitur
    input_data = [gender, usia, semester, ipk] + srq_answers
    feature_names = (
        ['Gender', 'Usia', 'Semester', 'IPK'] +
        [f'SRQ{i}' for i in range(1, 30)]
    )

    df_input = pd.DataFrame([input_data], columns=feature_names)

    # Preprocessing
    input_scaled = scaler.transform(df_input)
    input_pca = pca.transform(input_scaled)

    # Prediksi
    prediction = model.predict(input_pca)[0]
    probability = model.predict_proba(input_pca)[0][1]

    # Hasil Prediksi
    st.markdown("---")
    st.subheader("📊 Hasil Prediksi")

    # Jika Terindikasi
    if prediction == 1:
        st.error("❗ Anda Terindikasi Risiko Depresi")
        st.write(f"Probabilitas: **{probability:.2f}**")

        st.subheader("💡 Rekomendasi Berdasarkan Jawaban Anda")
        for idx, ans in enumerate(srq_answers, start=1):
            if ans == 1 and idx in srq_recommendations:
                st.write(f"- {srq_recommendations[idx]}")

    # Jika Tidak Terindikasi
    else:
        st.success("✅ Anda Tidak Terindikasi Risiko Depresi")
        st.write(f"Probabilitas: **{probability:.2f}**")

        st.subheader("💡 Saran untuk Anda")
        st.write("""
        - Pertahankan pola hidup sehat dan manajemen stres.
        - Jaga keseimbangan antara akademik dan aktivitas pribadi.
        - Luangkan waktu untuk istirahat dan aktivitas yang menyenangkan.
        """)
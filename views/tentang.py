import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st, utils, config

data = utils.guard_data_loaded()
stat = data["statistik"]
t = utils.get_theme()

st.markdown("<div style='margin-top: 36px;'></div>", unsafe_allow_html=True)
utils.page_header("Informasi", "Tentang & Metodologi",
                  "Sumber data, metode analisis, dan keterbatasan dashboard IKU Jawa Timur.")

with st.container(border=True):
    utils.section_label("Sumber Data", "Asal Data")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            f"**IKU (Indeks Kualitas Udara)**\n\n"
            f"Dinas Lingkungan Hidup (DLH) Provinsi Jawa Timur\n\n"
            f"Periode: 2023\u20132025\n\n"
            f"38 kabupaten/kota"
        )
    with c2:
        st.markdown(
            f"**Kepadatan Penduduk**\n\n"
            f"DP3AK Provinsi Jawa Timur\n\n"
            f"Periode terbaru: {stat.get('periode_kepadatan','-')}\n\n"
            f"Tersedia 31/38 kab/kota"
        )
    c3, c4 = st.columns(2)
    with c3:
        st.markdown(
            f"**Curah Hujan**\n\n"
            f"Dinas PU SDA Provinsi Jawa Timur\n\n"
            f"Rerata per wilayah sungai\n\n"
            f"Tersedia 31/38 kab/kota"
        )
    with c4:
        st.markdown(
            f"**GeoJSON Peta**\n\n"
            f"Batas administrasi Jawa Timur\n\n"
            f"38 kabupaten/kota\n\n"
            f"Feature ID: Kabupaten/Kota"
        )

st.markdown("")

with st.container(border=True):
    utils.section_label("Metode Analisis", "Teknik & Pendekatan")
    metode = [
        ("Korelasi Pearson", "Mengukur hubungan linear antara IKU dengan kepadatan penduduk dan curah hujan. Nilai r berkisar -1 hingga +1; p < 0,05 dianggap signifikan secara statistik. Hanya 31 kab/kota dengan data lengkap."),
        ("Regresi Linear Berganda", "Memodelkan IKU sebagai fungsi dari kepadatan dan curah hujan: IKU = \u03b2\u2080 + \u03b2\u2081\u00b7Kepadatan + \u03b2\u2082\u00b7CurahHujan. R\u00b2 menunjukkan proporsi varians IKU yang dapat dijelaskan kedua prediktor."),
        ("K-Means Clustering", "Mengelompokkan 31 kab/kota menjadi 3 profil berdasarkan IKU, kepadatan, dan curah hujan. StandardScaler digunakan untuk normalisasi fitur; n=3 klaster, random_state=42."),
    ]
    for judul, isi in metode:
        st.markdown(f"**{judul}**")
        st.markdown(f'<div class="muted-box">{isi}</div>', unsafe_allow_html=True)

st.markdown("")

with st.container(border=True):
    utils.section_label("Keterbatasan", "Batasan & Catatan")
    hilang = stat.get("kabupaten_tanpa_kepadatan", [])
    st.markdown(
        f"**7 kabupaten tanpa data pelengkap:** {', '.join([x.title() for x in hilang])}\n\n"
        f"Data kepadatan penduduk dan curah hujan dari DP3AK dan PU SDA belum tersedia untuk "
        f"7 kabupaten (Blitar, Kediri, Madiun, Malang, Mojokerto, Pasuruan, Probolinggo). "
        f"Oleh karena itu, analisis korelasi, regresi, dan K-Means hanya menggunakan 31/38 wilayah.\n\n"
        f"**Periode data berbeda antar OPD.** IKU tersedia tahunan (2023\u20132025), "
        f"sedangkan kepadatan penduduk menggunakan periode terbaru ({stat.get('periode_kepadatan','-')}) "
        f"dan curah hujan menggunakan nilai rerata jangka panjang.\n\n"
        f"**Ukuran sampel kecil.** n=31 untuk regresi berganda dengan 2 prediktor. "
        f"Hasil bersifat indikatif, bukan kausal. Diperlukan data longitudinal lebih panjang "
        f"untuk inferensi yang lebih kuat."
    )

st.markdown("")

with st.container(border=True):
    utils.section_label("Kontak", "Penanggung Jawab")
    st.markdown(
        f"**Dinas Komunikasi dan Informatika (Diskominfo) Provinsi Jawa Timur**\n\n"
        f"Dashboard ini dikembangkan sebagai bagian dari inisiatif Satu Data Jatim "
        f"untuk mendukung pengambilan keputusan berbasis data di bidang kualitas udara.\n\n"
        f"**Update terakhir:** {config.TANGGAL_UPDATE_DASHBOARD}"
    )

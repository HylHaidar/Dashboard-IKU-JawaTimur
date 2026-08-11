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
            f"        **Kepadatan Penduduk**\n\n"
            f"DP3AK Provinsi Jawa Timur\n\n"
            f"2025 (Final \u2014 38/38 kab/kota)"
        )
    c3, c4, c5 = st.columns(3)
    with c3:
        st.markdown(
            f"**Curah Hujan**\n\n"
            f"Dinas PU SDA Provinsi Jawa Timur\n\n"
            f"Rerata per wilayah sungai\n\n"
            f"Tersedia 31/38 kab/kota"
        )
    with c4:
        st.markdown(
            f"**Kendaraan Bermotor**\n\n"
            f"BPS Jawa Timur\n\n"
            f"2020\u20132025\n\n"
            f"38/38 kab/kota"
        )
    with c5:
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
        ("Korelasi Pearson", "Mengukur hubungan linear antara IKU dengan kepadatan penduduk, curah hujan, dan jumlah kendaraan bermotor. Nilai r berkisar -1 hingga +1; p < 0,05 dianggap signifikan secara statistik."),
        ("Regresi Linear Berganda", "Memodelkan IKU sebagai fungsi dari kendaraan, kepadatan, dan curah hujan: IKU = \u03b2\u2080 + \u03b2\u2081\u00b7Kendaraan + \u03b2\u2082\u00b7Kepadatan + \u03b2\u2083\u00b7CurahHujan. R\u00b2 menunjukkan proporsi varians IKU yang dapat dijelaskan ketiga prediktor."),
        ("K-Means Clustering", "Mengelompokkan wilayah menjadi 3 profil berdasarkan IKU, kendaraan bermotor, kepadatan, dan curah hujan. StandardScaler untuk normalisasi fitur; n=3 klaster, random_state=42."),
    ]
    for judul, isi in metode:
        st.markdown(f"**{judul}**")
        st.markdown(f'<div class="muted-box">{isi}</div>', unsafe_allow_html=True)

st.markdown("")

with st.container(border=True):
    utils.section_label("Keterbatasan", "Batasan & Catatan")
    hilang = stat.get("kabupaten_tanpa_curah_hujan", [])
    st.markdown(
        f"**{len(hilang)} kabupaten tanpa data curah hujan:** {', '.join([x.title() for x in hilang])}\n\n"
        f"Data curah hujan dari PU SDA belum tersedia untuk "
        f"{len(hilang)} kabupaten ({', '.join([x.title() for x in hilang])}). "
        f"Oleh karena itu, analisis korelasi, regresi, dan K-Means hanya menggunakan "
        f"{38-len(hilang)}/38 wilayah (yang memiliki data curah hujan).\n\n"
        f"**Kepadatan penduduk dan kendaraan bermotor sudah tersedia 38/38 kab/kota.**\n\n"
        f"**Periode data berbeda antar OPD.** IKU tersedia tahunan (2023\u20132025), "
        f"sedangkan kepadatan penduduk menggunakan periode terbaru ({stat.get('periode_kepadatan','-')}) "
        f"dan curah hujan menggunakan nilai rerata jangka panjang.\n\n"
        f"**Ukuran sampel kecil.** n={38-len(hilang)} untuk regresi berganda dengan 3 prediktor. "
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

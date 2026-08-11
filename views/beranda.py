import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import plotly.express as px, streamlit as st, utils

data = st.session_state["data"]
master, geojson = data["master"], data["geojson"]

t = utils.get_theme()
iku_colors = utils.get_iku_colors()

st.markdown("<div style='margin-top: 36px;'></div>", unsafe_allow_html=True)
utils.page_header("Satu Data Jatim \u00b7 Diskominfo", "Indeks Kualitas Udara Jawa Timur",
                  "IKU per Kabupaten/Kota \u2014 dari angka provinsi ke detail spasial.")

rata_25, rata_24 = master["iku_2025"].mean(), master["iku_2024"].mean()
hi = master.loc[master["iku_2025"].idxmax()]
lo = master.loc[master["iku_2025"].idxmin()]
n_baik = int((master["kategori_iku_2025"]=="Baik").sum())
n_sedang = int((master["kategori_iku_2025"]=="Sedang").sum())
n_kurang = int((master["kategori_iku_2025"]=="Kurang").sum())

c1,c2,c3,c4 = st.columns(4)
c1.metric("Rata-rata IKU 2025", f"{rata_25:.2f}", f"{rata_25-rata_24:+.2f} vs 2024", delta_color="off")
c2.metric("IKU Tertinggi", f"{hi['iku_2025']:.2f}", f"{hi['nama_kabupaten_kota'].title()}")
c3.metric("IKU Terendah", f"{lo['iku_2025']:.2f}", f"{lo['nama_kabupaten_kota'].title()}", delta_color="inverse")
with c4:
    st.markdown(
        f'<div class="stat-card">'
        f'<div class="stat-card-label">Kategori 2025</div>'
        f'<div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:6px;">'
        f'<span class="badge badge--baik" style="font-size:13px;padding:5px 12px;">{chr(0x1f7e2)} Baik: {n_baik}</span>'
        f'<span class="badge badge--sedang" style="font-size:13px;padding:5px 12px;">{chr(0x1f535)} Sedang: {n_sedang}</span>'
        f'<span class="badge badge--kurang" style="font-size:13px;padding:5px 12px;">{chr(0x1f7e1)} Kurang: {n_kurang}</span>'
        f'</div></div>',
        unsafe_allow_html=True,
    )
st.caption("Sumber: DLH, DP3AK, BPS, PU SDA Provinsi Jawa Timur")

st.markdown("")

with st.container(border=True):
    cm, cs = st.columns([3,2])
    with cm:
        utils.section_label("Sebaran Wilayah", "Peta IKU 2025")
        fig = px.choropleth(
            master, geojson=geojson, locations="nama_geojson",
            featureidkey="properties.Kabupaten/Kota", color="iku_2025",
            color_continuous_scale=utils.config.CHOROPLETH_SCALE, hover_name="nama_kabupaten_kota",
            hover_data={"iku_2025":":.2f","kategori_iku_2025":True},
            labels={"iku_2025":"IKU","kategori_iku_2025":"Kategori"},
        )
        fig.update_traces(marker_line_color="#FFF", marker_line_width=0.5)
        fig.update_geos(fitbounds="locations", visible=False, bgcolor="rgba(0,0,0,0)")
        fig.update_layout(height=320, margin=dict(l=0,r=0,t=0,b=0),
                          coloraxis_colorbar=dict(title="IKU",thickness=12),
                          font_family="Inter", font_color=t["text"],
                          paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, width="stretch", config=utils.config.plotly_config("peta_home"))
    with cs:
        utils.section_label("Sorotan", "Kesenjangan Wilayah")
        selisih = hi["iku_2025"] - lo["iku_2025"]
        st.markdown(f"**IKU tertinggi:** {hi['nama_kabupaten_kota'].title()} ({hi['iku_2025']:.2f})\n\n"
                     f"**IKU terendah:** {lo['nama_kabupaten_kota'].title()} ({lo['iku_2025']:.2f})\n\n"
                     f"**Selisih:** {selisih:.2f} poin")
        baik = chr(0x1f7e2)
        sedang = chr(0x1f535)
        kurang = chr(0x1f7e1)
        st.markdown(f'<div class="info-box">Kategori 2025:<br>'
                     f'<span class="badge badge--baik">{baik} Baik: {n_baik}</span> '
                     f'<span class="badge badge--sedang">{sedang} Sedang: {n_sedang}</span> '
                     f'<span class="badge badge--kurang">{kurang} Kurang: {n_kurang}</span></div>', unsafe_allow_html=True)
        st.page_link("views/peta_sebaran.py", label="Lihat peta lengkap \u2192")

st.markdown("")
utils.section_label("Navigasi", "Jelajahi Dashboard")
halamans = [
    ("01","views/tren_iku.py","Tren IKU","2023\u20132025"),
    ("02","views/peta_sebaran.py","Peta & Sebaran","Peta interaktif & ranking"),
    ("03","views/korelasi_faktor.py","Korelasi & Faktor","Hubungan dengan kepadatan & hujan"),
    ("04","views/perbandingan.py","Perbandingan","Bandingkan 2\u20134 wilayah"),
    ("05","views/insight_rekomendasi.py","Insight & Rekomendasi","Temuan & saran instansi"),
    ("06","views/tentang.py","Tentang","Sumber data & metodologi"),
]
nc = st.columns(6)
for i,(no,path,judul,desk) in enumerate(halamans):
    with nc[i]:
        with st.container(border=True):
            st.markdown(f'<div class="nav-card"><span class="nav-card-no">{no}</span><span class="nav-card-title">{judul}</span></div>', unsafe_allow_html=True)
            st.caption(desk)
            st.page_link(path, label="Buka \u2192")

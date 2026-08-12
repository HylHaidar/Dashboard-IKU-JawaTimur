import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import plotly.express as px, plotly.graph_objects as go, streamlit as st, utils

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

# DONUT RING CHARTS — 4 KPI cards
def donut_chart(value, max_val, color, label, sublabel=""):
    fig = go.Figure(go.Indicator(
        mode="gauge+number", value=value,
        number={"font": {"size": 28, "color": color}, "suffix": "", "valueformat": ".0f"},
        gauge={
            "axis": {"range": [0, max_val], "visible": False},
            "bar": {"color": color, "thickness": 0.12},
            "bgcolor": "rgba(0,0,0,0)",
            "borderwidth": 0,
            "steps": [{"range": [0, max_val], "color": t["ring_track"]}],
        },
        title={"text": "", "font": {"size": 0}},
        domain={"x": [0, 1], "y": [0, 1]},
    ))
    fig.update_layout(
        height=140, margin=dict(l=0, r=0, t=0, b=20),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_family="Inter",
    )
    return fig

col_iku, col_b, col_s, col_k = st.columns(4)
with col_iku:
    st.markdown(f'<div class="kpi-ring">'
                f'<div class="kpi-ring-label">IKU Rata-rata 2025</div></div>', unsafe_allow_html=True)
    st.plotly_chart(donut_chart(rata_25, 100, t["primary"], ""), config=utils.config.plotly_config("ring_iku"))
    st.caption(f"vs 2024: {rata_25-rata_24:+.1f}")
with col_b:
    st.markdown(f'<div class="kpi-ring">'
                f'<div class="kpi-ring-label">Kategori Baik</div></div>', unsafe_allow_html=True)
    st.plotly_chart(donut_chart(n_baik, 38, t["iku_baik"], ""), config=utils.config.plotly_config("ring_baik"))
    st.caption(f"{n_baik} dari 38 kab/kota")
with col_s:
    st.markdown(f'<div class="kpi-ring">'
                f'<div class="kpi-ring-label">Kategori Sedang</div></div>', unsafe_allow_html=True)
    st.plotly_chart(donut_chart(n_sedang, 38, t["iku_sedang"], ""), config=utils.config.plotly_config("ring_sedang"))
    st.caption(f"{n_sedang} dari 38 kab/kota")
with col_k:
    st.markdown(f'<div class="kpi-ring">'
                f'<div class="kpi-ring-label">Kategori Kurang</div></div>', unsafe_allow_html=True)
    st.plotly_chart(donut_chart(n_kurang, 38, t["iku_kurang"], ""), config=utils.config.plotly_config("ring_kurang"))
    st.caption(f"{n_kurang} dari 38 kab/kota")

st.caption("Sumber: DLH, DP3AK, BPS, PU SDA Provinsi Jawa Timur")

st.markdown("")

# PETA + PANEL KANAN
with st.container(border=True):
    cm, cs = st.columns([3, 2])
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
        fig.update_layout(height=360, margin=dict(l=0,r=0,t=0,b=0),
                          coloraxis_colorbar=dict(title="IKU",thickness=12),
                          font_family="Inter", font_color=t["text"],
                          paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, width="stretch", config=utils.config.plotly_config("peta_home"))
    with cs:
        utils.section_label("Ringkasan", "Kesenjangan & Status Data")
        hi_nama = hi["nama_kabupaten_kota"].title()
        lo_nama = lo["nama_kabupaten_kota"].title()
        selisih = hi["iku_2025"] - lo["iku_2025"]
        st.markdown(f'<div class="summary-panel">'
                    f'<div class="summary-panel-title">{chr(0x1f4ca)} Profil Provinsi</div>'
                    f'<div class="summary-panel-subtitle">38 wilayah, IKU 2025</div>'
                    f'<div class="info-row"><div class="info-row-icon">{chr(0x1f3c6)}</div>'
                    f'<div class="info-row-body"><div class="info-row-label">Tertinggi</div>'
                    f'<div class="info-row-value" style="color:{t["iku_baik"]};">{hi_nama} ({hi["iku_2025"]:.1f})</div></div></div>'
                    f'<div class="info-row"><div class="info-row-icon">{chr(0x26a0)}</div>'
                    f'<div class="info-row-body"><div class="info-row-label">Terendah</div>'
                    f'<div class="info-row-value" style="color:{t["iku_kurang"]};">{lo_nama} ({lo["iku_2025"]:.1f})</div></div></div>'
                    f'<div class="info-row"><div class="info-row-icon">{chr(0x2195)}</div>'
                    f'<div class="info-row-body"><div class="info-row-label">Selisih</div>'
                    f'<div class="info-row-value">{selisih:.1f} poin</div></div></div>'
                    f'<div style="margin-top:14px;display:flex;flex-wrap:wrap;gap:6px;">'
                    f'<span class="badge badge--baik">{chr(0x1f7e2)} Baik: {n_baik}</span>'
                    f'<span class="badge badge--sedang">{chr(0x1f535)} Sedang: {n_sedang}</span>'
                    f'<span class="badge badge--kurang">{chr(0x1f7e1)} Kurang: {n_kurang}</span>'
                    f'</div>'
                    f'<div style="margin-top:14px;display:flex;flex-wrap:wrap;gap:6px;">'
                    f'<span class="status-badge status-badge--met">Kepadatan</span>'
                    f'<span class="status-badge status-badge--notmet">Curah Hujan 31/38</span>'
                    f'<span class="status-badge status-badge--met">Kendaraan</span>'
                    f'</div></div>', unsafe_allow_html=True)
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

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import plotly.graph_objects as go, streamlit as st, utils

data = utils.guard_data_loaded()
master, tren = data["master"], data["tren"]
t = utils.get_theme()

st.markdown("<div style='margin-top: 36px;'></div>", unsafe_allow_html=True)
utils.page_header("Evolusi Waktu", "Tren IKU 2023\u20132025", "Perubahan IKU dari waktu ke waktu, provinsi hingga per wilayah.")

# provinsi
with st.container(border=True):
    utils.section_label("Tren Provinsi", "Rata-rata IKU Jawa Timur")
    pt = tren.groupby("tahun")["iku"].mean().reset_index()
    pt["ts"] = pt["tahun"].astype(str)
    fig = go.Figure(go.Scatter(x=pt["ts"], y=pt["iku"], mode="lines+markers+text",
                               text=[f"{v:.1f}" for v in pt["iku"]], textposition="top center",
                               line=dict(color=t["primary"], width=3),
                               marker=dict(size=12, color=t["primary"])))
    fig.update_layout(height=300, margin=dict(t=30,l=10,r=10,b=10),
                      font_family="Inter", font_color=t["text"],
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      yaxis=dict(gridcolor=t["border"],range=[60,95]),
                      xaxis=dict(gridcolor=t["border"]), showlegend=False)
    st.plotly_chart(fig, width="stretch", config=utils.config.plotly_config("tren_prov"))

    d24 = pt.loc[pt["tahun"]==2024,"iku"].values[0] - pt.loc[pt["tahun"]==2023,"iku"].values[0]
    d25 = pt.loc[pt["tahun"]==2025,"iku"].values[0] - pt.loc[pt["tahun"]==2024,"iku"].values[0]
    st.markdown(f'<div class="note-box">Rata-rata IKU: 23\u219224 <strong>{d24:+.2f}</strong> poin; 24\u219225 <strong>{d25:+.2f}</strong> poin</div>', unsafe_allow_html=True)

st.markdown("")

# delta
master["d23_25"] = master["iku_2025"] - master["iku_2023"]
with st.container(border=True):
    utils.section_label("Delta", "Perubahan IKU 2023 \u2192 2025")
    ca, cb = st.columns(2)
    with ca:
        up = master.nlargest(10,"d23_25").sort_values("d23_25")
        fig1 = go.Figure(go.Bar(x=up["d23_25"], y=up["nama_kabupaten_kota"].str.title(), orientation="h",
                                marker_color=[t["success"] if v>0 else t["danger"] for v in up["d23_25"]],
                                text=[f"{v:+.1f}" for v in up["d23_25"]], textposition="outside"))
        fig1.update_layout(height=360, margin=dict(t=10,l=10,r=25,b=10), showlegend=False,
                           font_family="Inter",font_color=t["text"],
                           paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
                           yaxis=dict(gridcolor=t["border"]),xaxis=dict(gridcolor=t["border"]))
        st.plotly_chart(fig1, width="stretch", config=utils.config.plotly_config("d_up"))
        st.caption("10 wilayah dengan kenaikan IKU terbesar")
    with cb:
        dn = master.nsmallest(10,"d23_25").sort_values("d23_25")
        fig2 = go.Figure(go.Bar(x=dn["d23_25"], y=dn["nama_kabupaten_kota"].str.title(), orientation="h",
                                marker_color=[t["success"] if v>0 else t["danger"] for v in dn["d23_25"]],
                                text=[f"{v:+.1f}" for v in dn["d23_25"]], textposition="outside"))
        fig2.update_layout(height=360, margin=dict(t=10,l=10,r=25,b=10), showlegend=False,
                           font_family="Inter",font_color=t["text"],
                           paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
                           yaxis=dict(gridcolor=t["border"]),xaxis=dict(gridcolor=t["border"]))
        st.plotly_chart(fig2, width="stretch", config=utils.config.plotly_config("d_down"))
        st.caption("10 wilayah dengan penurunan IKU terbesar")

st.markdown("")
with st.container(border=True):
    utils.section_label("Tabel", "Ranking IKU 2025 & Perubahan")
    cari = st.text_input("Cari Kabupaten/Kota", placeholder="Ketik nama wilayah...", key="cari_tren")
    tb = master[["nama_kabupaten_kota","iku_2023","iku_2024","iku_2025","d23_25","kategori_iku_2025"]].sort_values("iku_2025", ascending=False)
    if cari:
        tb = tb[tb["nama_kabupaten_kota"].str.contains(cari, case=False, na=False)]
    utils.judul_tabel("Ranking berdasarkan IKU 2025")
    utils.tabel_rapi(tb, height=500)
    utils.tombol_unduh_csv(tb, "iku_tren.csv", key="dl_tren")

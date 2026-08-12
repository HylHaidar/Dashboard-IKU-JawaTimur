import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import plotly.express as px, streamlit as st, utils

data = utils.guard_data_loaded()
master, geojson = data["master"], data["geojson"]
t = utils.get_theme()
iku_colors = utils.get_iku_colors()

st.markdown("<div style='margin-top: 36px;'></div>", unsafe_allow_html=True)
utils.page_header("Eksplorasi Spasial", "Peta & Sebaran IKU",
                  "Peta interaktif dengan kategori IKU dan ranking lengkap 38 kab/kota.")

thn = st.radio("Pilih Tahun", [2025, 2024, 2023], index=0, horizontal=True, key="peta_thn")
ci, ck = f"iku_{thn}", f"kategori_iku_{thn}"

with st.container(border=True):
    utils.section_label("Peta", f"Sebaran IKU {thn}")
    fig = px.choropleth(
        master, geojson=geojson, locations="nama_geojson",
        featureidkey="properties.Kabupaten/Kota", color=ck,
        color_discrete_map=iku_colors,
        hover_name="nama_kabupaten_kota",
        hover_data={ci:":.2f"},
        labels={ci:"IKU",ck:"Kategori"},
        category_orders={ck:["Baik","Sedang","Kurang"]},
    )
    fig.update_traces(marker_line_color="#FFF", marker_line_width=0.5)
    fig.update_geos(fitbounds="locations", visible=False, bgcolor="rgba(0,0,0,0)")
    fig.update_layout(height=460, margin=dict(l=0,r=0,t=0,b=0),
                      font_family="Inter",font_color=t["text"],
                      paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
                      legend=dict(orientation="h",y=-0.05))
    st.plotly_chart(fig, width="stretch", config=utils.config.plotly_config(f"pmap_{thn}"))

    nb = int((master[ck]=="Baik").sum())
    ns = int((master[ck]=="Sedang").sum())
    nk = int((master[ck]=="Kurang").sum())
    st.markdown(f'<div class="info-box">'
                f'<strong>IKU {thn}:</strong> '
                f'<span class="badge badge--baik">{chr(0x1f7e2)} Baik: {nb}</span> '
                f'<span class="badge badge--sedang">{chr(0x1f535)} Sedang: {ns}</span> '
                f'<span class="badge badge--kurang">{chr(0x1f7e1)} Kurang: {nk}</span></div>', unsafe_allow_html=True)

st.markdown("")

with st.container(border=True):
    utils.section_label("Ranking", f"Tabel IKU {thn}")
    flt = st.multiselect("Filter", ["Baik","Sedang","Kurang"], default=["Baik","Sedang","Kurang"], key="fkat_peta")
    cari = st.text_input("Cari Kabupaten/Kota", placeholder="Ketik nama wilayah...", key="cari_peta")
    tb = master[master[ck].isin(flt)][["nama_kabupaten_kota",ci,ck]].sort_values(ci, ascending=False)
    if cari:
        tb = tb[tb["nama_kabupaten_kota"].str.contains(cari, case=False, na=False)]
    utils.judul_tabel(f"{len(tb)} wilayah terpilih")
    utils.tabel_rapi(tb, height=440)
    utils.tombol_unduh_csv(tb, f"iku_rank_{thn}.csv", key=f"dlrk_{thn}")

st.markdown("")

with st.container(border=True):
    utils.section_label("Visual Ranking", f"IKU {thn} \u2014 Bar Chart")
    import plotly.graph_objects as go
    pdf = master.sort_values(ci)
    fig_bar = go.Figure(go.Bar(
        x=pdf[ci], y=pdf["nama_kabupaten_kota"].str.title(), orientation="h",
        marker_color=[iku_colors.get(k,"#9CA3AF") for k in pdf[ck]],
        text=[f"{v:.1f}" for v in pdf[ci]], textposition="outside",
        textfont=dict(color=t["text"], size=10),
    ))
    fig_bar.update_layout(height=700, margin=dict(t=10,l=10,r=30,b=10),
                          font_family="Inter",font_color=t["text"],
                          paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
                          yaxis=dict(gridcolor=t["border"],categoryorder="total ascending"),
                          xaxis=dict(gridcolor=t["border"]),showlegend=False)
    fig_bar.add_vline(x=master[ci].mean(), line_dash="dash", line_color=t["primary"], line_width=1.5,
                      annotation=dict(text=f"Rata ({master[ci].mean():.1f})",font=dict(color=t["primary"])))
    st.plotly_chart(fig_bar, width="stretch", config=utils.config.plotly_config(f"bar_{thn}"))

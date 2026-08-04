import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
import plotly.graph_objects as go, streamlit as st, utils

data = utils.guard_data_loaded()
master = data["master"]
t = utils.get_theme()
iku_colors = utils.get_iku_colors()

st.markdown("<div style='margin-top: 36px;'></div>", unsafe_allow_html=True)
utils.page_header("Bandingkan Wilayah", "Perbandingan Kabupaten/Kota",
                  "Pilih 2\u20134 wilayah untuk dibandingkan secara berdampingan.")

semua = sorted(master["nama_kabupaten_kota"].str.title().tolist())
terpilih = st.multiselect("Pilih 2\u20134 Kabupaten/Kota", semua, max_selections=4, key="banding_multiselect")

if not terpilih:
    st.info("Pilih minimal 2 kabupaten/kota dari daftar di atas.")
    st.stop()

selected_upper = [x.upper() for x in terpilih]
df = master[master["nama_kabupaten_kota"].isin(selected_upper)].copy()
df = df.set_index("nama_kabupaten_kota").reindex(selected_upper).reset_index()

st.markdown("")

# --- Metric Cards IKU per tahun ---
utils.section_label("Ringkasan", "IKU per Wilayah")
thns = [2023, 2024, 2025]
for i, (_, row) in enumerate(df.iterrows()):
    nama = row["nama_kabupaten_kota"].title()
    cols = st.columns(4)
    with cols[0]:
        st.markdown(f"<strong>{nama}</strong>", unsafe_allow_html=True)
    for j, thn in enumerate(thns):
        ci = f"iku_{thn}"
        ck = f"kategori_iku_{thn}"
        val = row[ci]
        kat = row.get(ck, "")
        warna = iku_colors.get(kat, t["text"])
        with cols[j + 1]:
            st.markdown(
                f'<div class="stat-card" style="min-height:auto;padding:12px 10px;">'
                f'<div class="stat-card-label">{thn}</div>'
                f'<div class="stat-card-value" style="font-size:1.3rem;color:{warna};">{val:.2f}</div>'
                f'<div style="font-size:10px;font-weight:700;color:{warna};">{kat if pd.notna(kat) else "\u2014"}</div>'
                f'</div>',
                unsafe_allow_html=True
            )
    if i < len(df) - 1:
        st.markdown("<hr style='margin:6px 0;opacity:0.3'>", unsafe_allow_html=True)

st.markdown("")

# --- Mini Line Chart Tren ---
utils.section_label("Tren", "IKU 2023\u20132025 per Wilayah")
fig_tren = go.Figure()
for _, row in df.iterrows():
    nama = row["nama_kabupaten_kota"].title()
    vals = [row[f"iku_{thn}"] for thn in thns]
    kat25 = row.get("kategori_iku_2025", "")
    warna = iku_colors.get(kat25, t["primary"])
    fig_tren.add_trace(go.Scatter(
        x=["2023", "2024", "2025"], y=vals, mode="lines+markers",
        name=nama, line=dict(color=warna, width=2.5),
        marker=dict(size=10, color=warna),
        text=[f"{v:.1f}" for v in vals], textposition="top center",
    ))
fig_tren.update_layout(
    height=320, margin=dict(t=10, l=10, r=10, b=10),
    font_family="Inter", font_color=t["text"],
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    yaxis=dict(gridcolor=t["border"], range=[55, 100]),
    xaxis=dict(gridcolor=t["border"]),
    legend=dict(orientation="h", y=1.08),
)
st.plotly_chart(fig_tren, width="stretch", config=utils.config.plotly_config("banding_tren"))

st.markdown("")

# --- Kepadatan & Curah Hujan ---
utils.section_label("Pelengkap", "Kepadatan & Curah Hujan")
ada_kepadatan = df["kepadatan_penduduk"].notna().any()
ada_curah = df["curah_hujan_mm"].notna().any()

if ada_kepadatan or ada_curah:
    cp, cc = st.columns(2)
    with cp:
        if ada_kepadatan:
            fig_k = go.Figure(go.Bar(
                x=df["nama_kabupaten_kota"].str.title(),
                y=df["kepadatan_penduduk"],
                marker_color=t["primary"],
                text=[f"{v:,.0f}" if pd.notna(v) else "\u2014" for v in df["kepadatan_penduduk"]],
                textposition="outside",
            ))
            fig_k.update_layout(
                title="Kepadatan (jiwa/km\u00b2)", height=260, margin=dict(t=30, l=10, r=10, b=10),
                font_family="Inter", font_color=t["text"],
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                yaxis=dict(gridcolor=t["border"]), xaxis=dict(gridcolor=t["border"]),
            )
            st.plotly_chart(fig_k, width="stretch", config=utils.config.plotly_config("banding_kepadatan"))
        else:
            st.markdown('<div class="muted-box">Data kepadatan tidak tersedia untuk wilayah terpilih.</div>', unsafe_allow_html=True)
    with cc:
        if ada_curah:
            fig_c = go.Figure(go.Bar(
                x=df["nama_kabupaten_kota"].str.title(),
                y=df["curah_hujan_mm"],
                marker_color=t["accent"],
                text=[f"{v:,.0f}" if pd.notna(v) else "\u2014" for v in df["curah_hujan_mm"]],
                textposition="outside",
            ))
            fig_c.update_layout(
                title="Curah Hujan (mm)", height=260, margin=dict(t=30, l=10, r=10, b=10),
                font_family="Inter", font_color=t["text"],
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                yaxis=dict(gridcolor=t["border"]), xaxis=dict(gridcolor=t["border"]),
            )
            st.plotly_chart(fig_c, width="stretch", config=utils.config.plotly_config("banding_curah"))
        else:
            st.markdown('<div class="muted-box">Data curah hujan tidak tersedia untuk wilayah terpilih.</div>', unsafe_allow_html=True)
else:
    st.markdown('<div class="muted-box">Data kepadatan penduduk & curah hujan tidak tersedia untuk wilayah yang dipilih.</div>', unsafe_allow_html=True)

st.markdown("")

# --- Tabel ringkasan ---
utils.section_label("Detail", "Data Lengkap Wilayah Terpilih")
kolom_banding = ["nama_kabupaten_kota", "iku_2023", "iku_2024", "iku_2025",
                 "kategori_iku_2025", "kepadatan_penduduk", "curah_hujan_mm"]
tb = df[kolom_banding].copy()
tb["nama_kabupaten_kota"] = tb["nama_kabupaten_kota"].str.title()
utils.tabel_rapi(tb, height=220)
utils.tombol_unduh_csv(tb, "perbandingan.csv", key="dl_banding")

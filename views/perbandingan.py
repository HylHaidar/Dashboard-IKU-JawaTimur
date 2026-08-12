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

thns = [2023, 2024, 2025]

# --- TABS PER WILAYAH ---
if len(terpilih) >= 2:
    tab_labels = [x.title() for x in terpilih]
    tabs = st.tabs(tab_labels)
    for idx, tab in enumerate(tabs):
        with tab:
            row = df.iloc[idx]
            nama = row["nama_kabupaten_kota"].title()
            mc1, mc2, mc3 = st.columns(3)
            for j, thn in enumerate(thns):
                ci = f"iku_{thn}"
                ck = f"kategori_iku_{thn}"
                val = row[ci]
                kat = row.get(ck, "")
                warna = iku_colors.get(kat, t["text"])
                with [mc1, mc2, mc3][j]:
                    utils.stat_card(f"IKU {thn}", f"{val:.2f}", delta=kat, warna=warna)
            st.markdown("")

            # Info panel kanan-style per wilayah
            kpadat = row["kepadatan_penduduk"]
            chujan = row["curah_hujan_mm"]
            kend25 = row.get("kendaraan_2025", None)
            status_kepadatan = "met" if pd.notna(kpadat) else "notmet"
            status_curah = "met" if pd.notna(chujan) else "notmet"
            status_kendaraan = "met" if pd.notna(kend25) else "notmet"

            st.markdown(f'<div class="summary-panel">'
                        f'<div class="summary-panel-title">{chr(0x1f4cb)} Status Data</div>'
                        f'<div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:14px;">'
                        f'<span class="status-badge status-badge--{status_kepadatan}">Kepadatan</span>'
                        f'<span class="status-badge status-badge--{status_curah}">Curah Hujan</span>'
                        f'<span class="status-badge status-badge--{status_kendaraan}">Kendaraan</span>'
                        f'</div>'
                        f'<div class="info-row"><div class="info-row-icon">{chr(0x1f30d)}</div>'
                        f'<div class="info-row-body"><div class="info-row-label">Kepadatan</div>'
                        f'<div class="info-row-value">{kpadat:,.0f} jiwa/km\u00b2</div></div></div>' if pd.notna(kpadat) else ''
                        f'<div class="info-row"><div class="info-row-icon">{chr(0x1f4a7)}</div>'
                        f'<div class="info-row-body"><div class="info-row-label">Curah Hujan</div>'
                        f'<div class="info-row-value">{chujan:,.0f} mm</div></div></div>' if pd.notna(chujan) else ''
                        f'<div class="info-row"><div class="info-row-icon">{chr(0x1f699)}</div>'
                        f'<div class="info-row-body"><div class="info-row-label">Kendaraan 2025</div>'
                        f'<div class="info-row-value">{kend25:,.0f}</div></div></div>' if pd.notna(kend25) else ''
                        f'</div>', unsafe_allow_html=True)

# --- SIDE-BY-SIDE SUMMARY ---
st.markdown("")
utils.section_label("Ringkasan", "IKU per Wilayah")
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
                f'</div>', unsafe_allow_html=True
            )
    if i < len(df) - 1:
        st.markdown("<hr style='margin:6px 0;opacity:0.3'>", unsafe_allow_html=True)

st.markdown("")

# --- Line Chart Tren ---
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

# --- Bar Charts ---
utils.section_label("Pelengkap", "Kepadatan, Curah Hujan & Kendaraan")
ada_kepadatan = df["kepadatan_penduduk"].notna().any()
ada_curah = df["curah_hujan_mm"].notna().any()
ada_kendaraan = df["kendaraan_2025"].notna().any()

def bar_fig(x_vals, y_vals, title, color):
    fig = go.Figure(go.Bar(
        x=x_vals, y=y_vals, marker_color=color,
        text=[f"{v:,.0f}" if pd.notna(v) else "\u2014" for v in y_vals],
        textposition="outside",
    ))
    fig.update_layout(title=title, height=260, margin=dict(t=30, l=10, r=10, b=10),
                      font_family="Inter", font_color=t["text"],
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      yaxis=dict(gridcolor=t["border"]), xaxis=dict(gridcolor=t["border"]))
    return fig

names = df["nama_kabupaten_kota"].str.title()
cols_list = []
if ada_kepadatan: cols_list.append(("kepadatan_penduduk", "Kepadatan (jiwa/km\u00b2)", t["primary"]))
if ada_curah: cols_list.append(("curah_hujan_mm", "Curah Hujan (mm)", t["accent"]))
if ada_kendaraan: cols_list.append(("kendaraan_2025", "Kendaraan 2025", t["success"]))

if cols_list:
    ncols = min(len(cols_list), 3)
    columns = st.columns(ncols)
    for i, (col_name, title, color) in enumerate(cols_list):
        with columns[i]:
            st.plotly_chart(
                bar_fig(names, df[col_name], title, color),
                width="stretch", config=utils.config.plotly_config(f"banding_{col_name}")
            )
else:
    st.markdown('<div class="muted-box">Data pelengkap tidak tersedia untuk wilayah yang dipilih.</div>', unsafe_allow_html=True)

st.markdown("")

# --- Tabel ---
utils.section_label("Detail", "Data Lengkap Wilayah Terpilih")
kolom_banding = ["nama_kabupaten_kota", "iku_2023", "iku_2024", "iku_2025",
                 "kategori_iku_2025", "kepadatan_penduduk", "curah_hujan_mm",
                 "kendaraan_2023", "kendaraan_2024", "kendaraan_2025"]
tb = df[kolom_banding].copy()
tb["nama_kabupaten_kota"] = tb["nama_kabupaten_kota"].str.title()
utils.tabel_rapi(tb, height=220)
utils.tombol_unduh_csv(tb, "perbandingan.csv", key="dl_banding")

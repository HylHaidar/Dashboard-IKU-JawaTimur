import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import plotly.express as px, streamlit as st, utils

data = utils.guard_data_loaded()
master, stat = data["master"], data["statistik"]
t = utils.get_theme()

st.markdown("<div style='margin-top: 36px;'></div>", unsafe_allow_html=True)
utils.page_header("Analisis Faktor", "Korelasi IKU dengan Kepadatan, Curah Hujan & Kendaraan",
                  "Menguji hubungan IKU terhadap tiga variabel: kepadatan penduduk, curah hujan, dan jumlah kendaraan bermotor.")

thn = st.radio("Pilih Tahun", [2025, 2024, 2023], index=0, horizontal=True, key="korelasi_thn")
ci = f"iku_{thn}"
ck = f"kendaraan_{thn}"
ts = str(thn)

hilang = stat.get("kabupaten_tanpa_curah_hujan", [])
if hilang:
    hl = ", ".join([x.title() for x in hilang])
    st.markdown(f'<div class="warning-box"><strong>Keterbatasan:</strong> Data curah hujan belum tersedia untuk '
                f'{len(hilang)} kabupaten: <em>{hl}</em>. Analisis korelasi/regresi/klaster hanya menggunakan '
                f'31/38 wilayah.</div>', unsafe_allow_html=True)

corr_all = stat.get("korelasi", {})
reg_all = stat.get("regresi", {})

corr = corr_all.get(ts, {})
reg = reg_all.get(ts, {})

r_p = corr.get("kepadatan_penduduk", {}).get("r", 0); p_p = corr.get("kepadatan_penduduk", {}).get("p", 1)
r_h = corr.get("curah_hujan_mm", {}).get("r", 0); p_h = corr.get("curah_hujan_mm", {}).get("p", 1)
r_k = corr.get("kendaraan_bermotor", {}).get("r", 0); p_k = corr.get("kendaraan_bermotor", {}).get("p", 1)

c1, c2, c3 = st.columns(3)
with c1: utils.stat_card("IKU \u2194 Kepadatan", f"r = {r_p:.3f}", f"p = {p_p:.3f}", delta_positif=p_p<0.05)
with c2: utils.stat_card("IKU \u2194 Curah Hujan", f"r = {r_h:.3f}", f"p = {p_h:.3f}", delta_positif=p_h<0.05)
with c3: utils.stat_card("IKU \u2194 Kendaraan", f"r = {r_k:.3f}", f"p = {p_k:.3f}", delta_positif=p_k<0.05)

st.markdown("")

nobs = int(reg.get("n_obs", 0))
utils.section_label("Regresi", f"Model Linear Berganda ({thn}) \u2014 n={nobs}")
st.markdown(
    f'<div class="info-box"><strong>IKU = \u03b2\u2080 + \u03b2\u2081\u00b7Kendaraan + \u03b2\u2082\u00b7Kepadatan + \u03b2\u2083\u00b7CurahHujan</strong><br>'
    f'R\u00b2 = {reg.get("r_squared",0):.3f} \u00b7 '
    f'\u03b2\u2081 (Kendaraan) = {reg.get("coef_kendaraan",0):.8f} (p={reg.get("p_kendaraan",1):.4f}) \u00b7 '
    f'\u03b2\u2082 (Kepadatan) = {reg.get("coef_kepadatan",0):.6f} (p={reg.get("p_kepadatan",1):.4f}) \u00b7 '
    f'\u03b2\u2083 (CurahHujan) = {reg.get("coef_curah_hujan",0):.6f} (p={reg.get("p_curah_hujan",1):.4f})</div>',
    unsafe_allow_html=True
)

st.markdown("")

cdf = master.dropna(subset=[ci, "kepadatan_penduduk", "curah_hujan_mm", ck])
with st.container(border=True):
    utils.section_label("Scatter", f"IKU vs Variabel Pelengkap ({thn})")
    sa, sb = st.columns(2)
    with sa:
        fig1 = px.scatter(cdf, x="kepadatan_penduduk", y=ci, color="tipe_wilayah",
                          color_discrete_map={"Kabupaten": t["primary"], "Kota": t["warning"]},
                          hover_name="nama_kabupaten_kota",
                          labels={"kepadatan_penduduk": "Kepadatan (jiwa/km\u00b2)", ci: f"IKU {thn}"},
                          trendline="ols", trendline_color_override=t["danger"])
        fig1.update_layout(height=350, margin=dict(t=10, l=10, r=10, b=10),
                           font_family="Inter", font_color=t["text"],
                           paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                           xaxis=dict(gridcolor=t["border"]), yaxis=dict(gridcolor=t["border"], range=[60,95]),
                           legend=dict(orientation="h", y=1.04))
        st.plotly_chart(fig1, width="stretch", config=utils.config.plotly_config(f"sc_padat_{thn}"))
        st.caption("Kepadatan tinggi \u2192 IKU cenderung rendah")
    with sb:
        fig2 = px.scatter(cdf, x=ck, y=ci, color="tipe_wilayah",
                          color_discrete_map={"Kabupaten": t["primary"], "Kota": t["warning"]},
                          hover_name="nama_kabupaten_kota",
                          labels={ck: "Kendaraan Bermotor", ci: f"IKU {thn}"},
                          trendline="ols", trendline_color_override=t["success"])
        fig2.update_layout(height=350, margin=dict(t=10, l=10, r=10, b=10),
                           font_family="Inter", font_color=t["text"],
                           paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                           xaxis=dict(gridcolor=t["border"]), yaxis=dict(gridcolor=t["border"], range=[60,95]),
                           legend=dict(orientation="h", y=1.04))
        st.plotly_chart(fig2, width="stretch", config=utils.config.plotly_config(f"sc_kendaraan_{thn}"))
        st.caption("Banyak kendaraan \u2192 IKU cenderung rendah")

st.markdown("")

ck_cluster = f"cluster_{thn}"
with st.container(border=True):
    utils.section_label("Klaster", f"K-Means 3 Profil Wilayah ({thn})")
    cd2 = master.dropna(subset=[ck_cluster])
    if len(cd2):
        sm = cd2.groupby(ck_cluster)[[ci, "kepadatan_penduduk", "curah_hujan_mm", ck]].mean().round(1).reset_index()
        utils.tabel_rapi(sm)
        st.markdown("")
        fig3 = px.scatter(cd2, x="kepadatan_penduduk", y=ci, color=ck_cluster,
                          size=ck, hover_name="nama_kabupaten_kota",
                          labels={"kepadatan_penduduk": "Kepadatan", ci: "IKU", "cluster": "Klaster"},
                          color_continuous_scale=px.colors.qualitative.Set1)
        fig3.update_layout(height=400, margin=dict(t=10, l=10, r=10, b=10),
                           font_family="Inter", font_color=t["text"],
                           paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                           xaxis=dict(gridcolor=t["border"]), yaxis=dict(gridcolor=t["border"], range=[60,95]))
        st.plotly_chart(fig3, width="stretch", config=utils.config.plotly_config(f"clust_{thn}"))
        for c in sorted(cd2[ck_cluster].unique()):
            mem = cd2[cd2[ck_cluster] == c]["nama_kabupaten_kota"].tolist()
            st.markdown(f"**Klaster {int(c)}:** {', '.join([m.title() for m in mem])}")

st.markdown("")

if hilang:
    with st.container(border=True):
        utils.section_label("Data Belum Tersedia", f"{len(hilang)} Kabupaten Tanpa Curah Hujan")
        md = master[~master["data_curah_hujan_tersedia"]][["nama_kabupaten_kota", ci, f"kategori_iku_{thn}"]].sort_values(ci, ascending=False)
        utils.judul_tabel("IKU dari DLH tetap tersedia")
        utils.tabel_rapi(md, height=260)
        st.markdown('<div class="muted-box">Data curah hujan dari PU SDA belum tersedia untuk kabupaten di atas. Kepadatan penduduk dan kendaraan bermotor tersedia untuk seluruh 38 kab/kota.</div>', unsafe_allow_html=True)

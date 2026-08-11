import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st, utils

data = utils.guard_data_loaded()
master, stat = data["master"], data["statistik"]
t = utils.get_theme()

st.markdown("<div style='margin-top: 36px;'></div>", unsafe_allow_html=True)
utils.page_header("Temuan & Arah Kebijakan", "Insight & Rekomendasi",
                  "Dari analisis data ke aksi kebijakan untuk OPD terkait.")

b5 = master.nsmallest(5,"iku_2025")[["nama_kabupaten_kota","iku_2025","kategori_iku_2025"]]
bn = [r["nama_kabupaten_kota"].title() for _,r in b5.iterrows()]
bs = ", ".join(bn[:-1]) + f", dan {bn[-1]}" if len(bn)>1 else bn[0]

rata_25 = master["iku_2025"].mean()
corr_25 = stat.get("korelasi",{}).get("2025",{})
corr_p = corr_25.get("kepadatan_penduduk",{})
corr_h = corr_25.get("curah_hujan_mm",{})
corr_k = corr_25.get("kendaraan_bermotor",{})
hilang_curah = stat.get("kabupaten_tanpa_curah_hujan", [])

with st.container(border=True):
    utils.section_label("Temuan Utama", "Insight dari Analisis IKU")
    items = [
        dict(tag="Prioritas",warna="danger",glyph="!",judul="5 wilayah IKU terendah 2025",
             isi=f"<strong>{bs}</strong> \u2014 dalam kategori Kurang atau Sedang. Perlu intervensi prioritas dari DLH."),
        dict(tag="Tren",warna="warning",glyph="\u2198",
             judul=f"Penurunan IKU provinsi 2024\u21922025",
             isi=f"Rata-rata turun dari {master['iku_2024'].mean():.1f} ke {rata_25:.1f} ({rata_25-master['iku_2024'].mean():.1f} poin). Hampir seluruh wilayah terdampak."),
        dict(tag="Korelasi",warna="primary",glyph="\u221d",
             judul=f"Kepadatan penduduk berkorelasi negatif (r={corr_p.get('r',0):.3f})",
             isi="Semakin padat, IKU cenderung turun. Kota besar perlu strategi pengendalian emisi dan ruang terbuka hijau."),
        dict(tag="Korelasi",warna="primary",glyph="\u221d",
             judul=f"Curah hujan & IKU: r={corr_h.get('r',0):.3f}",
             isi="Hubungan curah hujan\u2013IKU belum kuat. Perlu data resolusi lebih tinggi untuk konfirmasi efek washout."),
        dict(tag="Korelasi",warna="primary",glyph="\u221d",
             judul=f"Kendaraan bermotor & IKU: r={corr_k.get('r',0):.3f}",
             isi="Jumlah kendaraan bermotor berkorelasi negatif dengan IKU \u2014 semakin banyak kendaraan, kualitas udara cenderung menurun."),
        dict(tag="Data",warna="muted",glyph="\u2026",
             judul=f"Data curah hujan {len(hilang_curah)} kab/kota belum lengkap",
             isi=f"Curah hujan dari PU SDA belum tersedia untuk {', '.join([x.title() for x in hilang_curah])}. Kepadatan penduduk dan kendaraan bermotor sudah lengkap 38/38 kab/kota."),
    ]
    kartu = "".join(
        f'<div class="rekom-card rekom-card--{r["warna"]}">'
        f'<div class="rekom-card-top"><span class="rekom-card-glyph">{r["glyph"]}</span>'
        f'<span class="rekom-card-tag">{r["tag"]}</span></div>'
        f'<div class="rekom-card-judul">{r["judul"]}</div>'
        f'<div class="rekom-card-isi">{r["isi"]}</div></div>' for r in items
    )
    st.markdown(f'<div class="rekom-grid">{kartu}</div>', unsafe_allow_html=True)

st.markdown("")

with st.container(border=True):
    utils.section_label("Rekomendasi OPD", "Saran Kebijakan")
    opd = [
        dict(tag="DLH",warna="danger",glyph="D",judul="Dinas Lingkungan Hidup",
             isi="Pemantauan intensif 5 wilayah IKU terendah. Tinjau ulang izin emisi industri di zona merah. Tambah stasiun pemantau di kota padat."),
        dict(tag="DP3AK",warna="warning",glyph="P",judul="DP3AK",
             isi="Data kepadatan penduduk kini sudah lengkap 38/38 kab/kota. Lanjutkan pembaruan berkala setiap semester."),
        dict(tag="PU SDA",warna="primary",glyph="A",judul="PU Sumber Daya Air / BPBD",
             isi=f"Dokumentasikan data curah hujan {len(hilang_curah)} kabupaten: {', '.join([x.title() for x in hilang_curah])}. Pola hujan berguna untuk mitigasi kualitas udara musiman."),
        dict(tag="Bappeda",warna="muted",glyph="B",judul="Bappeda & Dishub",
             isi="Integrasikan IKU ke tata ruang. Wilayah padat+IKU rendah perlu transportasi publik, pengendalian emisi, dan RTH."),
    ]
    ko = "".join(
        f'<div class="rekom-card rekom-card--{r["warna"]}">'
        f'<div class="rekom-card-top"><span class="rekom-card-glyph">{r["glyph"]}</span>'
        f'<span class="rekom-card-tag">{r["tag"]}</span></div>'
        f'<div class="rekom-card-judul">{r["judul"]}</div>'
        f'<div class="rekom-card-isi">{r["isi"]}</div></div>' for r in opd
    )
    st.markdown(f'<div class="rekom-grid">{ko}</div>', unsafe_allow_html=True)

st.markdown("")

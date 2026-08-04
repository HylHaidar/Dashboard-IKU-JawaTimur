# Dashboard Indeks Kualitas Udara (IKU) Jawa Timur

Dashboard interaktif Streamlit untuk memvisualisasikan Indeks Kualitas Udara (IKU) per Kabupaten/Kota di Provinsi Jawa Timur, periode 2023–2025.

## Struktur Folder

```
dashboard-iku-jatim/
├── .streamlit/
│   └── config.toml          # Konfigurasi tema Streamlit (light mode)
├── assets/
│   └── geojson/
│       └── jatim_38_kabkota.geojson   # Peta kabupaten/kota Jatim
├── data/
│   └── processed/
│       ├── iku_master.csv           # Dataset gabungan (IKU + kepadatan + curah hujan)
│       ├── iku_tren.csv             # Format long untuk tren
│       └── statistik_summary.json   # Ringkasan korelasi, regresi, dan keterbatasan data
├── views/
│   ├── beranda.py                   # Halaman beranda & overview
│   ├── tren_iku.py                  # Tren IKU 2023–2025
│   ├── peta_sebaran.py              # Peta choropleth & ranking
│   ├── korelasi_faktor.py           # Korelasi, regresi, klasterisasi
│   ├── perbandingan.py              # Perbandingan 2–4 kabupaten/kota
│   ├── insight_rekomendasi.py       # Insight & rekomendasi ke instansi
│   └── tentang.py                   # Sumber data, metodologi, keterbatasan, kontak
├── app.py                           # Entry point utama
├── config.py                        # Konfigurasi umum (warna, path, label)
├── data_loader.py                   # Fungsi load data dengan caching
├── utils.py                         # Fungsi bantu (CSS, tabel, kartu, dll.)
├── preprocess.py                    # Script preprocessing data (run sekali)
├── requirements.txt               # Dependensi Python
└── README.md                        # Dokumentasi ini
```

## Dataset

1. **IKU** — Dinas Lingkungan Hidup Provinsi Jawa Timur, 2023–2025, 38 kabupaten/kota.
2. **Kepadatan Penduduk** — DP3AK Jatim, 2023-S2 s.d. 2025-S1, **31 kabupaten/kota** (7 kabupaten belum tersedia).
3. **Curah Hujan** — Dinas PU Sumber Daya Air Jatim, 2026-02 s.d. 2026-06, **31 kabupaten/kota**.

## Halaman Dashboard

| Halaman | Isi |
|---------|-----|
| **Beranda** | Metric cards overview, peta IKU 2025, sorotan kesenjangan, navigasi |
| **Tren IKU** | Tren provinsi 2023–2025, delta per wilayah, tabel ranking lengkap |
| **Peta & Sebaran** | Choropleth kategori IKU (Baik/Sedang/Kurang), filter tahun, ranking bar chart |
| **Korelasi & Faktor** | Scatter IKU vs kepadatan & curah hujan, regresi berganda, K-Means 3 klaster, **catatan eksplisit 7 kabupaten tanpa data pelengkap** |
| **Perbandingan** | Pilih 2–4 wilayah, bandingkan side-by-side: metric card IKU per tahun, mini line chart tren, kepadatan & curah hujan |
| **Insight & Rekomendasi** | Temuan utama, rekomendasi ke DLH, DP3AK, PU SDA, Bappeda |
| **Tentang** | Sumber data, periode data, metode analisis (korelasi Pearson, regresi berganda, K-Means), keterbatasan data, kontak instansi |

## Cara Menjalankan

```bash
# 1. Install dependensi
pip install -r requirements.txt

# 2. Jalankan preprocessing (jika belum)
python preprocess.py

# 3. Jalankan dashboard
streamlit run app.py
```

## Keterbatasan Data

Data kepadatan penduduk dan curah hujan hanya tersedia untuk **31 dari 38** kabupaten/kota. 7 kabupaten berikut belum tersedia datanya:
- Kabupaten Blitar
- Kabupaten Kediri
- Kabupaten Madiun
- Kabupaten Malang
- Kabupaten Mojokerto
- Kabupaten Pasuruan
- Kabupaten Probolinggo

Dashboard menampilkan data IKU untuk seluruh 38 kabupaten/kota, namun analisis korelasi, regresi, dan klasterisasi hanya menggunakan 31 wilayah dengan data lengkap. Ketujuh kabupaten tersebut ditandai secara eksplisit di halaman **Korelasi & Faktor**.
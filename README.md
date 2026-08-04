# Dashboard Indeks Kualitas Udara (IKU) Jawa Timur

Dashboard analitik interaktif Indeks Kualitas Udara (IKU) 38 kabupaten/kota di Provinsi Jawa Timur, dibangun untuk mendukung monitoring **Satu Data Jatim — Smart Province, Diskominfo Provinsi Jawa Timur**.

Dashboard ini tidak berhenti di angka provinsi. Fokus utamanya adalah **kesenjangan antarwilayah**: kabupaten/kota mana yang IKU-nya paling rendah, bagaimana hubungan kepadatan penduduk dan curah hujan terhadap kualitas udara, serta wilayah mana yang perlu diprioritaskan lebih dulu untuk intervensi kebijakan.

---

## Daftar Isi

1. [Ringkasan Proyek](#ringkasan-proyek)
2. [Fitur & Halaman Dashboard](#fitur--halaman-dashboard)
3. [Sumber Data](#sumber-data)
4. [Arsitektur & Alur Data](#arsitektur--alur-data)
5. [Struktur Direktori](#struktur-direktori)
6. [Metodologi Analitik](#metodologi-analitik)
7. [Instalasi & Menjalankan Secara Lokal](#instalasi--menjalankan-secara-lokal)
8. [Deployment](#deployment)
9. [Kamus Data & Kategori IKU](#kamus-data--kategori-iku)
10. [Keterbatasan & Catatan Metodologi](#keterbatasan--catatan-metodologi)
11. [Rencana Pengembangan Lanjutan](#rencana-pengembangan-lanjutan)
12. [Kontak](#kontak)

---

## Ringkasan Proyek

| | |
|---|---|
| **Tujuan** | Menyediakan gambaran kualitas udara Jawa Timur yang granular per kabupaten/kota, dilengkapi analisis korelasi dengan faktor kepadatan penduduk dan curah hujan, untuk mendukung pengambilan keputusan berbasis data di lingkungan Diskominfo Jatim. |
| **Cakupan wilayah** | 38 kabupaten/kota, Provinsi Jawa Timur |
| **Cakupan waktu** | 2023–2025 (IKU tahunan dari DLH), kepadatan penduduk (2023-S2 s.d. 2025-S1 dari DP3AK), curah hujan (Februari–Juni 2026 dari PU SDA) |
| **Skala analisis** | Provinsi sebagai satu kesatuan cerita besar, dengan granularitas tetap rinci di level kabupaten/kota di mana data tersedia |
| **Teknologi** | Python, Streamlit (multi-page, native st.navigation), Pandas, Plotly, SciPy, statsmodels, scikit-learn (K-Means) |
| **Konsumen** | Diskominfo Provinsi Jawa Timur, DLH, DP3AK, PU SDA, dan pihak yang membutuhkan pemetaan kualitas udara Jatim untuk perumusan kebijakan |

Seluruh pipeline pengolahan data (pivot, merge, kategorisasi, korelasi Pearson, regresi berganda, K-Means clustering) didokumentasikan penuh di script **preprocess.py**, dan dashboard ini adalah lapisan penyajian (presentation layer) dari hasil pipeline tersebut.

---

## Fitur & Halaman Dashboard

Dashboard terdiri dari 7 halaman, dapat diakses melalui sidebar (`app.py` → `st.navigation`):

| Halaman | File | Isi |
|---|---|---|
| **Beranda** | `views/beranda.py` | Empat metric card (rata-rata IKU 2025, IKU tertinggi, IKU terendah, badge kategori), peta choropleth IKU 2025, sorotan kesenjangan wilayah, grid navigasi 6 halaman |
| **Tren IKU** | `views/tren_iku.py` | Tren rata-rata IKU provinsi 2023–2025, delta perubahan per wilayah (top 10 naik/turun), tabel ranking lengkap, **pencarian kabupaten/kota** |
| **Peta & Sebaran** | `views/peta_sebaran.py` | Peta choropleth interaktif per kategori IKU (Baik/Sedang/Kurang) dengan **selector tahun 2023/2024/2025**, ranking bar chart, tabel dengan **filter kategori + pencarian kabupaten/kota** |
| **Korelasi & Faktor** | `views/korelasi_faktor.py` | Scatter plot IKU vs kepadatan penduduk & curah hujan dengan **selector tahun**, korelasi Pearson, regresi linear berganda, K-Means 3 klaster per tahun, tabel data 7 kab/kota tanpa data pelengkap |
| **Perbandingan** | `views/perbandingan.py` | Pilih 2–4 wilayah: metric card IKU per tahun, mini line chart tren 2023–2025, bar chart kepadatan & curah hujan, tabel detail + unduh CSV |
| **Insight & Rekomendasi** | `views/insight_rekomendasi.py` | Temuan utama analisis (5 wilayah IKU terendah, tren penurunan provinsi, korelasi signifikan), rekomendasi kebijakan per OPD (DLH, DP3AK, PU SDA, Bappeda) |
| **Tentang** | `views/tentang.py` | Sumber data, periode data, metodologi analitik, keterbatasan (7 kab/kota tanpa data pelengkap), kontak instansi penanggung jawab |

**Fitur interaktif yang ditonjolkan:**
- Pencarian kabupaten/kota langsung di tabel (tanpa scroll manual).
- Selector tahun di halaman korelasi — scatter, regresi, dan K-Means berubah sesuai tahun.
- Perbandingan side-by-side 2–4 wilayah.
- Unduh tabel sebagai CSV langsung dari dashboard (`utils.tombol_unduh_csv`).
- Palet warna RdYlBu (ramah buta warna) untuk choropleth.
- Responsivitas mobile: grid otomatis stack 1–2 kolom di layar sempit, tabel dapat di-scroll horizontal.

---

## Sumber Data

| Data | Sumber Resmi | Level | Periode |
|---|---|---|---|
| **IKU (Indeks Kualitas Udara)** | Dinas Lingkungan Hidup (DLH) Provinsi Jawa Timur | 38 kabupaten/kota | 2023–2025 |
| **Kepadatan Penduduk** | DP3AK Provinsi Jawa Timur | 31/38 kabupaten/kota | 2023-S2 s.d. 2025-S1 |
| **Curah Hujan** | Dinas PU SDA Provinsi Jawa Timur — Rerata per Wilayah Sungai | 31/38 kabupaten/kota | Februari–Juni 2026 |
| **GeoJSON Peta** | Batas administrasi 38 kabupaten/kota Jawa Timur | 38 kabupaten/kota | statis |

Data mentah disimpan di folder eksternal `iku_extracted/`, `kepadatan_extracted/`, dan `curah_extracted/`. Proses pivot, merge, kategorisasi, dan analisis statistik dilakukan sepenuhnya di **preprocess.py** — dashboard tidak melakukan pembersihan data saat runtime, hanya membaca hasil akhir yang sudah diproses.

---

## Arsitektur & Alur Data

```
         DLH Jatim (IKU CSV)
         DP3AK (Kepadatan CSV)
         PU SDA (Curah Hujan CSV)
         GeoJSON 38 kab/kota
                    |
                    v
    ┌──────────────────────────────────┐
    │  preprocess.py (run sekali)      │
    │  Pivot → Merge → Kategorisasi    │
    │  → Korelasi Pearson per tahun    │
    │  → Regresi Berganda per tahun    │
    │  → K-Means Clustering per tahun  │
    └──────────────┬───────────────────┘
                   │  ekspor .csv / .json
                   v
    ┌──────────────────────────┐
    │  data/processed/          │
    │  iku_master.csv           │
    │  iku_tren.csv             │
    │  statistik_summary.json   │
    └──────────┬───────────────┘
               │
               v
    ┌──────────────────────────┐
    │  data_loader.py           │
    │  (cache st.cache_data)    │
    └──────────┬───────────────┘
               │
               v
    ┌──────────────────────────┐
    │  app.py → st.navigation   │
    │  utils.py (CSS, komponen) │
    │  config.py (warna, label) │
    └──────────┬───────────────┘
               │
               v
    Dashboard Streamlit (browser)
```

Prinsip desain: **pipeline analitik berat (merge, korelasi, regresi, clustering) dikerjakan sekali di preprocess.py, bukan di runtime dashboard.** Dashboard hanya membaca file `.csv` dan `.json` yang sudah bersih dan siap divisualisasikan, sehingga load time tetap cepat.

---

## Struktur Direktori

```
dashboard-iku-jatim/
├── app.py                     # Entry point, konfigurasi navigasi & sidebar
├── config.py                  # Path data, palet warna, label kolom, plotly_config
├── data_loader.py             # Fungsi load data dengan caching (st.cache_data)
├── utils.py                   # Styling CSS custom, komponen UI (stat_card, tabel_rapi, badge)
├── preprocess.py              # Pipeline preprocessing data (run sekali)
├── requirements.txt           # Dependensi Python (versi persis)
├── .gitignore
├── README.md
├── .streamlit/
│   └── config.toml            # Konfigurasi tema Streamlit (light mode)
├── views/
│   ├── beranda.py             # Halaman beranda & overview
│   ├── tren_iku.py            # Tren IKU 2023–2025
│   ├── peta_sebaran.py        # Peta choropleth & ranking
│   ├── korelasi_faktor.py     # Korelasi, regresi, klasterisasi
│   ├── perbandingan.py        # Perbandingan 2–4 kabupaten/kota
│   ├── insight_rekomendasi.py # Insight & rekomendasi ke instansi
│   └── tentang.py             # Sumber data, metodologi, keterbatasan, kontak
├── assets/
│   └── geojson/
│       └── jatim_38_kabkota.geojson  # Peta kabupaten/kota Jatim
└── data/
    └── processed/             # Output preprocess.py, siap pakai dashboard
        ├── iku_master.csv     # Dataset gabungan (IKU + kepadatan + curah hujan + cluster per tahun)
        ├── iku_tren.csv       # Format long untuk tren
        └── statistik_summary.json  # Ringkasan korelasi, regresi, dan keterbatasan data per tahun
```

---

## Metodologi Analitik

Detail lengkap perhitungan ada di script **preprocess.py**. Ringkasan metodologi yang dipakai di dashboard:

### 1. Kategorisasi IKU
IKU per kabupaten/kota per tahun dikategorikan berdasarkan ambang batas:
- **Baik**: IKU ≥ 80
- **Sedang**: 66 ≤ IKU < 80
- **Kurang**: IKU < 66

Kategorisasi diterapkan untuk semua tahun (2023, 2024, 2025) secara independen.

### 2. Korelasi Pearson
Mengukur hubungan linear antara IKU dengan masing-masing variabel pelengkap (kepadatan penduduk dan curah hujan). Hanya 31 kab/kota dengan data lengkap yang diikutsertakan. Nilai r berkisar -1 hingga +1; p < 0,05 dianggap signifikan secara statistik. Perhitungan dilakukan per tahun (2023, 2024, 2025).

### 3. Regresi Linear Berganda
Memodelkan IKU sebagai fungsi linear dari kepadatan penduduk dan curah hujan:

**IKU = β₀ + β₁·Kepadatan + β₂·CurahHujan**

R² menunjukkan proporsi varians IKU yang dapat dijelaskan oleh kedua prediktor. Model di-fit menggunakan OLS (statsmodels) per tahun.

### 4. K-Means Clustering
Mengelompokkan 31 kab/kota menjadi 3 profil berdasarkan kombinasi IKU, kepadatan penduduk, dan curah hujan. Fitur distandarisasi dengan `StandardScaler`, n=3 klaster, `random_state=42`. Clustering dilakukan per tahun secara independen — satu wilayah bisa masuk klaster berbeda antar tahun. Hasil disimpan sebagai kolom `cluster_2023`, `cluster_2024`, `cluster_2025` di master CSV.

---

## Instalasi & Menjalankan Secara Lokal

### Prasyarat
- Python 3.10+
- pip

### Langkah

```bash
# 1. Clone repository
git clone https://github.com/USERNAME/dashboard-iku-jatim.git
cd dashboard-iku-jatim

# 2. (Opsional) buat virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependency
pip install -r requirements.txt

# 4. Jalankan preprocessing (generate data processed)
python preprocess.py

# 5. Jalankan dashboard
streamlit run app.py
```

Dashboard akan terbuka otomatis di `http://localhost:8501`.

### Dependency Utama

| Package | Versi | Kegunaan |
|---|---|---|
| streamlit | 1.60.0 | Framework dashboard (`st.navigation` & `st.Page`) |
| pandas | 2.2.3 | Manipulasi data |
| plotly | 6.9.0 | Visualisasi interaktif (choropleth, scatter, bar chart) |
| numpy | 2.1.3 | Komputasi numerik |
| scipy | 1.17.1 | Korelasi Pearson (`stats.pearsonr`) |
| scikit-learn | 1.9.0 | StandardScaler + K-Means clustering |
| statsmodels | 0.14.6 | Regresi OLS (Ordinary Least Squares) |

---

## Deployment

### Streamlit Cloud (disarankan, gratis)

1. Push repository ini ke GitHub
2. Buka [share.streamlit.io](https://share.streamlit.io)
3. Klik "New app"
4. Pilih repository, branch `main`, file `app.py`
5. Klik "Deploy"

URL publik akan menjadi `https://NAMA_APP.streamlit.app`.

Tema dashboard dikunci ke mode terang lewat `.streamlit/config.toml` dan styling CSS custom di `utils.py` agar tampilan konsisten di seluruh perangkat pengguna.

---

## Kamus Data & Kategori IKU

### Tabel utama: `iku_master.csv` (1 baris = 1 kabupaten/kota, 38 baris)

| Kolom | Deskripsi |
|---|---|
| nama_kabupaten_kota | Nama wilayah administratif (format uppercase) |
| iku_2023 / iku_2024 / iku_2025 | Indeks Kualitas Udara per tahun |
| kategori_iku_2023 / 2024 / 2025 | Kategori IKU: Baik / Sedang / Kurang |
| kepadatan_penduduk | Jumlah penduduk per km² (31/38 kab/kota) |
| curah_hujan_mm | Curah hujan rerata dalam mm (31/38 kab/kota) |
| tipe_wilayah | Kabupaten atau Kota |
| cluster_2023 / 2024 / 2025 | Hasil K-Means per tahun (0, 1, 2) |
| data_lengkap | Boolean: apakah data kepadatan & curah hujan tersedia |
| nama_geojson | Nama wilayah format GeoJSON (title case) |

### `statistik_summary.json`

| Key | Isi |
|---|---|
| korelasi.{tahun}.kepadatan_penduduk | r, p, signif |
| korelasi.{tahun}.curah_hujan_mm | r, p, signif |
| regresi.{tahun} | r_squared, adj_r_squared, n_obs, koefisien & p-value |
| kabupaten_tanpa_kepadatan | List 7 kabupaten tanpa data kepadatan |
| kabupaten_tanpa_curah_hujan | List 7 kabupaten tanpa data curah hujan |

Referensi label kolom yang ditampilkan ke pengguna (istilah teknis → label ramah-pengguna) didefinisikan terpusat di `config.py` (`LABEL_KOLOM`, `FORMAT_KOLOM`) — mengubah cara suatu kolom ditampilkan cukup dilakukan di satu tempat ini.

---

## Keterbatasan & Catatan Metodologi

Transparansi soal keterbatasan data adalah bagian dari standar analisis proyek ini:

1. **7 kabupaten tanpa data pelengkap.** Data kepadatan penduduk dan curah hujan dari DP3AK dan PU SDA belum tersedia untuk 7 kabupaten (Blitar, Kediri, Madiun, Malang, Mojokerto, Pasuruan, Probolinggo). Ketujuh wilayah ini **dikecualikan dari analisis korelasi, regresi, dan K-Means** — tidak dilakukan imputasi atau pengisian data fiktif. Wilayah-wilayah tersebut tetap ditampilkan di peta, tren, ranking, dan perbandingan (IKU dari DLH tetap tersedia), serta ditandai eksplisit dengan tabel "Data Belum Tersedia" di halaman Korelasi & Faktor.

2. **Ukuran sampel kecil.** n=31 untuk regresi berganda dengan 2 prediktor. Hasil bersifat indikatif, bukan kausal. Diperlukan data longitudinal lebih panjang untuk inferensi yang lebih kuat.

3. **Periode data berbeda antar OPD.** IKU tersedia tahunan (2023–2025), kepadatan penduduk menggunakan periode snapshot terbaru (2025-S1), dan curah hujan menggunakan rerata Feb–Jun 2026. Asumsi implisit: kepadatan penduduk dan pola curah hujan relatif stabil dalam jangka pendek sehingga nilai snapshot masih relevan untuk analisis korelasional.

4. **Klasifikasi IKU menggunakan ambang tetap**, bukan percentile-based. Ambang 80/66 dipakai konsisten untuk semua tahun, sehingga perubahan kategori antar tahun mencerminkan perubahan nilai IKU riil, bukan pergeseran distribusi.

5. **K-Means clustering bersifat eksploratif.** Jumlah klaster (n=3) dipilih untuk kemudahan interpretasi, bukan hasil elbow method. Klaster dihitung ulang per tahun secara independen, sehingga satu wilayah bisa berpindah klaster antar tahun. Label klaster (0, 1, 2) tidak memiliki makna ordinal — interpretasi dilakukan berdasarkan rata-rata karakteristik tiap klaster.

---

## Rencana Pengembangan Lanjutan

- [ ] Integrasi data IKU 2026 dari DLH (jika sudah tersedia).
- [ ] Melengkapi data kepadatan penduduk dan curah hujan 7 kabupaten dari DP3AK/PU SDA.
- [ ] Dashboard publik yang dapat diakses melalui domain khusus.
- [ ] Otomatisasi pipeline preprocessing — saat ini dijalankan manual setiap ada pembaruan data.

---

## Kontak

**Diskominfo Provinsi Jawa Timur**

Dashboard ini dikembangkan sebagai bagian dari inisiatif **Satu Data Jatim** untuk mendukung pengambilan keputusan berbasis data di bidang kualitas udara.

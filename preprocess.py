import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_PROCESSED = BASE_DIR / "data" / "processed"
DATA_PROCESSED.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------------
# 1. Load IKU
# ------------------------------------------------------------------
iku_raw = pd.read_csv(BASE_DIR / ".." / "iku_extracted" / "indeks_kualitas_udara_iku.csv")
iku_raw["nama_kabupaten_kota"] = iku_raw["nama_kabupaten_kota"].str.strip().str.upper()

iku_wide = iku_raw.pivot_table(
    index="nama_kabupaten_kota", columns="tahun",
    values="indeks_kualitas_udara", aggfunc="first"
).reset_index()
iku_wide.columns.name = None
iku_wide = iku_wide.rename(columns={2023: "iku_2023", 2024: "iku_2024", 2025: "iku_2025"})

iku_long = iku_raw[["nama_kabupaten_kota", "tahun", "indeks_kualitas_udara"]].copy()
iku_long = iku_long.rename(columns={"indeks_kualitas_udara": "iku", "tahun": "tahun"})

# ------------------------------------------------------------------
# 2. Load Kepadatan Penduduk FINAL (38 kab/kota, 2020-2026)
# ------------------------------------------------------------------
kep_raw = pd.read_csv("kepadatan_penduduk_final_2020_2026.csv")
kep_raw["nama_kabupaten_kota"] = kep_raw["nama_kabupaten_kota"].str.strip().str.upper()
kep_2025 = kep_raw[kep_raw["tahun"] == 2025][["nama_kabupaten_kota", "kepadatan_penduduk_per_km2"]].copy()
kep_2025 = kep_2025.rename(columns={"kepadatan_penduduk_per_km2": "kepadatan_penduduk"})
kep_2025["periode_kepadatan"] = "2025 (Final - 38 kab/kota)"

# ------------------------------------------------------------------
# 3. Load Curah Hujan
# ------------------------------------------------------------------
curah_raw = pd.read_csv(BASE_DIR / ".." / "curah_extracted" / "jmlh_crh_hjn_rrt_blnn_d_kbptnkt_brdsrkn_wlyh_sng.csv")
curah_raw["nama_kabupaten_kota"] = curah_raw["nama_kabupaten_kota"].str.strip().str.upper()
curah_nilai = curah_raw[curah_raw["kategori"].str.upper() == "JUMLAH CURAH HUJAN RERATA"]
curah_hujan = curah_nilai.groupby("nama_kabupaten_kota", as_index=False)["jumlah"].mean().rename(
    columns={"jumlah": "curah_hujan_mm"}
)

# ------------------------------------------------------------------
# 4. Load Kendaraan Bermotor FINAL (38 kab/kota, 2020-2025)
# ------------------------------------------------------------------
kend_raw = pd.read_csv("kendaraan_bermotor_final_2020_2025.csv")
kend_raw["nama_kabupaten_kota"] = kend_raw["nama_kabupaten_kota"].str.strip().str.upper()
kend_total = kend_raw.groupby(["nama_kabupaten_kota", "tahun"], as_index=False)["jumlah"].sum()
kend_total["tahun"] = kend_total["tahun"].astype(int)
kend_wide = kend_total.pivot_table(
    index="nama_kabupaten_kota", columns="tahun", values="jumlah", aggfunc="first"
).reset_index()
kend_wide.columns.name = None
kend_wide = kend_wide.rename(columns={2023: "kendaraan_2023", 2024: "kendaraan_2024", 2025: "kendaraan_2025"})

# ------------------------------------------------------------------
# 5. Merge all datasets
# ------------------------------------------------------------------
master = iku_wide.merge(kep_2025, on="nama_kabupaten_kota", how="left")
master = master.merge(curah_hujan, on="nama_kabupaten_kota", how="left")
master = master.merge(kend_wide, on="nama_kabupaten_kota", how="left")

# Kategorisasi IKU
def kategori_iku(x):
    if pd.isna(x): return np.nan
    elif x >= 80: return "Baik"
    elif x >= 66: return "Sedang"
    else: return "Kurang"

for thn in [2023, 2024, 2025]:
    master[f"kategori_iku_{thn}"] = master[f"iku_{thn}"].apply(kategori_iku)

# Tipe wilayah
master["tipe_wilayah"] = master["nama_kabupaten_kota"].apply(
    lambda x: "Kota" if x.startswith("KOTA ") else "Kabupaten"
)

# GeoJSON name
def to_geojson_name(x):
    if x.startswith("KOTA "): return "Kota " + x[5:].title()
    elif x.startswith("KABUPATEN "): return "Kabupaten " + x[10:].title()
    return x.title()
master["nama_geojson"] = master["nama_kabupaten_kota"].apply(to_geojson_name)

# Data completeness flags
master["data_kepadatan_tersedia"] = master["kepadatan_penduduk"].notna()
master["data_curah_hujan_tersedia"] = master["curah_hujan_mm"].notna()
master["data_kendaraan_tersedia"] = master["kendaraan_2025"].notna()
master["data_lengkap"] = master["data_kepadatan_tersedia"] & master["data_curah_hujan_tersedia"] & master["data_kendaraan_tersedia"]

s_all = set(master["nama_kabupaten_kota"])
hilang_kepadatan = sorted(s_all - set(kep_2025["nama_kabupaten_kota"]))
hilang_curah = sorted(s_all - set(curah_hujan["nama_kabupaten_kota"]))
hilang_kendaraan = sorted(s_all - set(kend_wide["nama_kabupaten_kota"]))

print("Tanpa kepadatan:", hilang_kepadatan)
print("Tanpa curah hujan:", hilang_curah)
print("Tanpa kendaraan:", hilang_kendaraan)
print(f"Data lengkap: {master['data_lengkap'].sum()} kab/kota")

# ------------------------------------------------------------------
# 6. Korelasi, Regresi 3-prediktor, K-Means 4-fitur per tahun
# ------------------------------------------------------------------
from scipy import stats
import statsmodels.api as sm
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

tahun_list = [2023, 2024, 2025]
corr_results = {}
reg_results = {}

for thn in tahun_list:
    ci = f"iku_{thn}"
    ck = f"kendaraan_{thn}"
    cdf = master.dropna(subset=[ci, "kepadatan_penduduk", "curah_hujan_mm", ck])
    print(f"{thn}: {len(cdf)} kab/kota")

    corr_tahun = {}
    for cv, lb in [
        (ck, "kendaraan_bermotor"),
        ("kepadatan_penduduk", "kepadatan_penduduk"),
        ("curah_hujan_mm", "curah_hujan_mm"),
    ]:
        r, p = stats.pearsonr(cdf[ci], cdf[cv])
        corr_tahun[lb] = {"r": r, "p": p, "signif": p < 0.05}

    X = cdf[[ck, "kepadatan_penduduk", "curah_hujan_mm"]]
    X = sm.add_constant(X)
    model = sm.OLS(cdf[ci], X).fit()
    reg_tahun = {
        "r_squared": model.rsquared,
        "adj_r_squared": model.rsquared_adj,
        "n_obs": int(model.nobs),
        "coef_kendaraan": model.params[ck],
        "p_kendaraan": model.pvalues[ck],
        "coef_kepadatan": model.params["kepadatan_penduduk"],
        "p_kepadatan": model.pvalues["kepadatan_penduduk"],
        "coef_curah_hujan": model.params["curah_hujan_mm"],
        "p_curah_hujan": model.pvalues["curah_hujan_mm"],
    }

    cf = cdf[[ci, ck, "kepadatan_penduduk", "curah_hujan_mm"]]
    scaler = StandardScaler()
    fs = scaler.fit_transform(cf)
    km = KMeans(n_clusters=3, random_state=42, n_init=10)
    pred = km.fit_predict(fs)
    cdf = cdf.copy()
    cdf[f"cluster_{thn}"] = pred
    master = master.merge(
        cdf[["nama_kabupaten_kota", f"cluster_{thn}"]], on="nama_kabupaten_kota", how="left"
    )
    corr_results[str(thn)] = corr_tahun
    reg_results[str(thn)] = reg_tahun

# ------------------------------------------------------------------
# 7. Save
# ------------------------------------------------------------------
master.to_csv(DATA_PROCESSED / "iku_master.csv", index=False)
iku_long.to_csv(DATA_PROCESSED / "iku_tren.csv", index=False)

import json
with open(DATA_PROCESSED / "statistik_summary.json", "w", encoding="utf-8") as f:
    json.dump({
        "korelasi": corr_results,
        "regresi": reg_results,
        "kabupaten_tanpa_kepadatan": hilang_kepadatan,
        "kabupaten_tanpa_curah_hujan": hilang_curah,
        "kabupaten_tanpa_kendaraan": hilang_kendaraan,
        "periode_kepadatan": "2025 (Final - 38 kab/kota)",
    }, f, indent=2, default=str)

print("SELESAI")
print(f"Master: {len(master)} baris x {len(master.columns)} kolom")
print(f"Tren: {len(iku_long)} baris")
print(f"Data lengkap: {master['data_lengkap'].sum()} kab/kota")

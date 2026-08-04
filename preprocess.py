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

# Pivot to wide format for trend analysis
iku_wide = iku_raw.pivot_table(
    index="nama_kabupaten_kota",
    columns="tahun",
    values="indeks_kualitas_udara",
    aggfunc="first"
).reset_index()
iku_wide.columns.name = None
iku_wide = iku_wide.rename(columns={2023: "iku_2023", 2024: "iku_2024", 2025: "iku_2025"})

# Long format for trend charts
iku_long = iku_raw[["nama_kabupaten_kota", "tahun", "indeks_kualitas_udara"]].copy()
iku_long = iku_long.rename(columns={"indeks_kualitas_udara": "iku", "tahun": "tahun"})

# ------------------------------------------------------------------
# 2. Load Kepadatan Penduduk
# ------------------------------------------------------------------
kepadatan_raw = pd.read_csv(BASE_DIR / ".." / "kepadatan_extracted" / "kepadatan_penduduk_jawa_timur.csv")
kepadatan_raw["nama_kabupaten_kota"] = kepadatan_raw["nama_kabupaten_kota"].str.strip().str.upper()

# Use latest non-zero period
kepadatan_nonzero = kepadatan_raw[kepadatan_raw["jumlah_penduduk_per_km2"] > 0]
periode_terbaru = sorted(kepadatan_nonzero["periode_update"].unique())[-1]
kepadatan_period = (
    kepadatan_nonzero[kepadatan_nonzero["periode_update"] == periode_terbaru]
    .groupby("nama_kabupaten_kota", as_index=False)["jumlah_penduduk_per_km2"]
    .mean()
)
kepadatan = kepadatan_period.rename(
    columns={"jumlah_penduduk_per_km2": "kepadatan_penduduk"}
)
kepadatan["periode_kepadatan"] = periode_terbaru

# ------------------------------------------------------------------
# 3. Load Curah Hujan
# ------------------------------------------------------------------
curah_raw = pd.read_csv(BASE_DIR / ".." / "curah_extracted" / "jmlh_crh_hjn_rrt_blnn_d_kbptnkt_brdsrkn_wlyh_sng.csv")
curah_raw["nama_kabupaten_kota"] = curah_raw["nama_kabupaten_kota"].str.strip().str.upper()

curah_nilai = curah_raw[curah_raw["kategori"].str.upper() == "JUMLAH CURAH HUJAN RERATA"]
curah_hujan = (
    curah_nilai.groupby("nama_kabupaten_kota", as_index=False)["jumlah"]
    .mean()
    .rename(columns={"jumlah": "curah_hujan_mm"})
)

# ------------------------------------------------------------------
# 4. Identify missing kabupaten
# ------------------------------------------------------------------
s_iku = set(iku_wide["nama_kabupaten_kota"])
s_kepadatan = set(kepadatan["nama_kabupaten_kota"])
s_curah = set(curah_hujan["nama_kabupaten_kota"])

hilang_kepadatan = sorted(s_iku - s_kepadatan)
hilang_curah = sorted(s_iku - s_curah)

print("Kab/kota tanpa data kepadatan:", hilang_kepadatan)
print("Kab/kota tanpa data curah hujan:", hilang_curah)

# ------------------------------------------------------------------
# 5. Merge all datasets
# ------------------------------------------------------------------
master = iku_wide.merge(kepadatan, on="nama_kabupaten_kota", how="left")
master = master.merge(curah_hujan, on="nama_kabupaten_kota", how="left")

# Add kategori IKU for latest year (2025)
def kategori_iku(x):
    if pd.isna(x):
        return np.nan
    elif x >= 80:
        return "Baik"
    elif x >= 66:
        return "Sedang"
    else:
        return "Kurang"

master["kategori_iku_2025"] = master["iku_2025"].apply(kategori_iku)
master["kategori_iku_2024"] = master["iku_2024"].apply(kategori_iku)
master["kategori_iku_2023"] = master["iku_2023"].apply(kategori_iku)

# Add tipe wilayah (Kabupaten vs Kota)
master["tipe_wilayah"] = master["nama_kabupaten_kota"].apply(
    lambda x: "Kota" if x.startswith("KOTA ") else "Kabupaten"
)

# Add geojson-compatible name (title case: "Kabupaten Pacitan", "Kota Surabaya")
def to_geojson_name(x):
    if x.startswith("KOTA "):
        return "Kota " + x[5:].title()
    elif x.startswith("KABUPATEN "):
        return "Kabupaten " + x[10:].title()
    return x.title()

master["nama_geojson"] = master["nama_kabupaten_kota"].apply(to_geojson_name)

# Add flag for data availability
master["data_kepadatan_tersedia"] = master["kepadatan_penduduk"].notna()
master["data_curah_hujan_tersedia"] = master["curah_hujan_mm"].notna()
master["data_lengkap"] = master["data_kepadatan_tersedia"] & master["data_curah_hujan_tersedia"]

# ------------------------------------------------------------------
# 6. Compute correlations, regression, and K-Means per year
# ------------------------------------------------------------------
from scipy import stats
import statsmodels.api as sm
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

tahun_list = [2023, 2024, 2025]
corr_results = {}
reg_results = {}

for thn in tahun_list:
    col_iku = f"iku_{thn}"
    corr_df = master.dropna(subset=[col_iku, "kepadatan_penduduk", "curah_hujan_mm"])
    print(f"Data lengkap {thn}: {len(corr_df)} kab/kota")

    corr_tahun = {}
    for col_var in ["kepadatan_penduduk", "curah_hujan_mm"]:
        r, p = stats.pearsonr(corr_df[col_iku], corr_df[col_var])
        corr_tahun[col_var] = {"r": r, "p": p, "signif": p < 0.05}

    # Regression
    X = corr_df[["kepadatan_penduduk", "curah_hujan_mm"]]
    X = sm.add_constant(X)
    y = corr_df[col_iku]
    model = sm.OLS(y, X).fit()

    reg_tahun = {
        "r_squared": model.rsquared,
        "adj_r_squared": model.rsquared_adj,
        "n_obs": int(model.nobs),
        "coef_kepadatan": model.params["kepadatan_penduduk"],
        "p_kepadatan": model.pvalues["kepadatan_penduduk"],
        "coef_curah_hujan": model.params["curah_hujan_mm"],
        "p_curah_hujan": model.pvalues["curah_hujan_mm"],
    }

    # K-Means clustering per tahun
    cluster_features = corr_df[[col_iku, "kepadatan_penduduk", "curah_hujan_mm"]]
    scaler = StandardScaler()
    features_scaled = scaler.fit_transform(cluster_features)
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    pred = kmeans.fit_predict(features_scaled)
    corr_df = corr_df.copy()
    corr_df[f"cluster_{thn}"] = pred
    master = master.merge(
        corr_df[["nama_kabupaten_kota", f"cluster_{thn}"]],
        on="nama_kabupaten_kota",
        how="left"
    )

    corr_results[str(thn)] = corr_tahun
    reg_results[str(thn)] = reg_tahun

# ------------------------------------------------------------------
# 7. Save processed data
# ------------------------------------------------------------------
master.to_csv(DATA_PROCESSED / "iku_master.csv", index=False)
iku_long.to_csv(DATA_PROCESSED / "iku_tren.csv", index=False)

# Save correlation & regression summary as JSON
import json
with open(DATA_PROCESSED / "statistik_summary.json", "w", encoding="utf-8") as f:
    json.dump({
        "korelasi": corr_results,
        "regresi": reg_results,
        "kabupaten_tanpa_kepadatan": hilang_kepadatan,
        "kabupaten_tanpa_curah_hujan": hilang_curah,
        "periode_kepadatan": periode_terbaru,
    }, f, indent=2, default=str)

print("Data preprocessing selesai.")
print(f"Master: {len(master)} baris")
print(f"Tren: {len(iku_long)} baris")
print(f"Data lengkap: {master['data_lengkap'].sum()} kab/kota")

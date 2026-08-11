import json, pandas as pd, streamlit as st, config

@st.cache_data(show_spinner=False)
def load_geojson() -> dict:
    with open(config.PATH_GEOJSON, "r", encoding="utf-8") as f: return json.load(f)

@st.cache_data(show_spinner=False)
def load_master() -> pd.DataFrame:
    df = pd.read_csv(config.DATA_DIR / "iku_master.csv")
    for c in ["iku_2023","iku_2024","iku_2025","kepadatan_penduduk","curah_hujan_mm","cluster","cluster_2023","cluster_2024","cluster_2025","kendaraan_2023","kendaraan_2024","kendaraan_2025"]:
        if c in df.columns: df[c] = pd.to_numeric(df[c], errors="coerce")
    return df

@st.cache_data(show_spinner=False)
def load_tren() -> pd.DataFrame:
    df = pd.read_csv(config.DATA_DIR / "iku_tren.csv")
    df["iku"] = pd.to_numeric(df["iku"], errors="coerce")
    df["tahun"] = pd.to_numeric(df["tahun"], errors="coerce").astype(int)
    return df

@st.cache_data(show_spinner=False)
def load_statistik() -> dict:
    with open(config.DATA_DIR / "statistik_summary.json", "r", encoding="utf-8") as f: return json.load(f)

def load_all() -> dict:
    return {"master":load_master(),"tren":load_tren(),"geojson":load_geojson(),"statistik":load_statistik()}

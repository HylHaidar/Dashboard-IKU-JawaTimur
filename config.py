from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data" / "processed"
GEOJSON_DIR = BASE_DIR / "assets" / "geojson"

PATH_GEOJSON = GEOJSON_DIR / "jatim_38_kabkota.geojson"
GEOJSON_FEATURE_ID_KEY = "properties.Kabupaten/Kota"

SUMBER_IKU = "Dinas Lingkungan Hidup Provinsi Jawa Timur \u2014 IKU 2023-2025"
SUMBER_KEPADATAN = "DP3AK Provinsi Jawa Timur \u2014 Kepadatan Penduduk (2023-S2 s.d. 2025-S1)"
SUMBER_CURAH_HUJAN = "Dinas PU SDA Provinsi Jawa Timur \u2014 Curah Hujan Rerata per Wilayah Sungai (2026)"
SUMBER_KENDARAAN = "BPS Jawa Timur \u2014 Jumlah Kendaraan Bermotor per Kabupaten/Kota (2020-2025)"
TANGGAL_UPDATE_DASHBOARD = "Juli 2026"

LIGHT = dict(
    bg="#F8FAFC", bg_card="#FFFFFF", border="#E2E8F0", text="#0F172A", text_soft="#64748B",
    primary="#2563EB", primary_light="#EFF6FF", accent="#0EA5E9", success="#10B981",
    warning="#F59E0B", danger="#EF4444",
    iku_baik="#2563EB", iku_sedang="#F59E0B", iku_kurang="#DC2626",
    note_bg="#FFFBEB", note_border="#FDE68A",
    warn_bg="#FEF2F2", warn_border="#FECACA",
    info_bg="#EFF6FF", info_border="#BFDBFE",
    muted_bg="#F8FAFC", muted_border="#E2E8F0",
    caption_color="#64748B",
    nav_bg="#1E3A5F", nav_text="#FFFFFF", nav_hover="#2A4D7F", nav_active="#2563EB",
    ring_bg="#F1F5F9", ring_track="#E2E8F0",
    info_icon_bg="#F1F5F9", info_icon_fg="#64748B",
)

KATEGORI_IKU_WARNA = {"Baik": "#2563EB", "Sedang": "#F59E0B", "Kurang": "#DC2626"}

CHOROPLETH_SCALE = "RdYlBu"

FONT = "'Inter', -apple-system, BlinkMacSystemFont, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Fira Code', monospace"

LABEL_KOLOM = {
    "nama_kabupaten_kota": "Kabupaten/Kota", "iku_2023": "IKU 2023",
    "iku_2024": "IKU 2024", "iku_2025": "IKU 2025",
    "kategori_iku_2023": "Kat 2023", "kategori_iku_2024": "Kat 2024",
    "kategori_iku_2025": "Kat 2025", "kepadatan_penduduk": "Kepadatan (jiwa/km\u00b2)",
    "curah_hujan_mm": "Curah Hujan (mm)", "tipe_wilayah": "Tipe", "cluster": "Klaster",
    "tahun": "Tahun", "iku": "IKU", "delta_23_25": "\u0394 23\u219225",
    "cluster_2023": "Klaster 2023", "cluster_2024": "Klaster 2024", "cluster_2025": "Klaster 2025",
    "kendaraan_2023": "Kendaraan 2023", "kendaraan_2024": "Kendaraan 2024", "kendaraan_2025": "Kendaraan 2025",
}
KOLOM_TERSEMBUNYI = {"data_kepadatan_tersedia", "data_curah_hujan_tersedia", "data_kendaraan_tersedia", "data_lengkap", "periode_kepadatan", "nama_geojson"}
FORMAT_KOLOM = {"iku_2023":"angka","iku_2024":"angka","iku_2025":"angka","kepadatan_penduduk":"angka","curah_hujan_mm":"angka","cluster":"angka","delta_23_25":"angka","cluster_2023":"angka","cluster_2024":"angka","cluster_2025":"angka","kendaraan_2023":"angka","kendaraan_2024":"angka","kendaraan_2025":"angka"}

def plotly_config(nama: str) -> dict:
    return {
        "displaylogo": False, "displayModeBar": True,
        "modeBarButtonsToRemove": ["zoom2d","pan2d","select2d","lasso2d","zoomIn2d","zoomOut2d","autoScale2d","resetScale2d"],
        "toImageButtonOptions": {"format":"png","filename":nama,"scale":2},
    }

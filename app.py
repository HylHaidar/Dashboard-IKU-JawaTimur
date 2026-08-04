import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
import utils
from data_loader import load_all

st.set_page_config(page_title="IKU Jawa Timur", page_icon="\U0001f32b", layout="wide", initial_sidebar_state="expanded")

if "data" not in st.session_state:
    with st.spinner("Memuat data..."):
        st.session_state["data"] = load_all()

utils.apply_style()
data = st.session_state["data"]

with st.sidebar:
    st.markdown(
        f"""<details class="sidebar-header-details" open>
        <summary class="sidebar-header-summary">Indeks Kualitas Udara Jatim</summary>
        <div class="sidebar-header-body">
        <p>Dashboard IKU per Kabupaten/Kota di Jawa Timur, 2023\u20132025.</p>
        <p><strong>Sumber:</strong> DLH, DP3AK, PU SDA Prov. Jatim</p>
        </div></details>""",
        unsafe_allow_html=True,
    )

halaman = [
    st.Page("views/beranda.py", title="Beranda", icon=":material/space_dashboard:", default=True),
    st.Page("views/tren_iku.py", title="Tren IKU", icon=":material/trending_up:"),
    st.Page("views/peta_sebaran.py", title="Peta & Sebaran", icon=":material/map:"),
    st.Page("views/korelasi_faktor.py", title="Korelasi & Faktor", icon=":material/scatter_plot:"),
    st.Page("views/perbandingan.py", title="Perbandingan", icon=":material/compare_arrows:"),
    st.Page("views/insight_rekomendasi.py", title="Insight & Rekomendasi", icon=":material/lightbulb:"),
    st.Page("views/tentang.py", title="Tentang", icon=":material/info:"),
]
nav = st.navigation(halaman, position="sidebar")
nav.run()

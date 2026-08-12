import io, html as _h, pandas as pd, streamlit as st, config

def get_theme():
    return config.LIGHT

def get_iku_colors():
    return config.KATEGORI_IKU_WARNA

def apply_style():
    t = get_theme()
    st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

html, body, [class*="css"] {{ font-family: {config.FONT}; color: {t['text']}; }}
.stApp {{ background: {t['bg']} !important; }}

/* ── TRANSFORM SIDEBAR INTO TOP NAV ── */
section[data-testid="stSidebar"] {{
    position: fixed !important; top: 0 !important; left: 0 !important; right: 0 !important;
    width: 100% !important; height: 56px !important; z-index: 999 !important;
    background: {t['nav_bg']} !important; border-right: none !important;
    border-bottom: 1px solid rgba(255,255,255,0.08) !important;
    box-shadow: 0 1px 4px rgba(0,0,0,0.12) !important;
    transition: none !important; transform: none !important;
}}
section[data-testid="stSidebar"] div[data-testid="stSidebarNav"] {{
    display: flex !important; flex-direction: row !important; align-items: center !important;
    height: 56px !important; max-height: 56px !important; padding: 0 24px !important;
    overflow-x: auto !important; overflow-y: hidden !important;
    gap: 2px !important;
}}
section[data-testid="stSidebar"] div[data-testid="stSidebarNav"] ul {{
    display: flex !important; flex-direction: row !important; gap: 2px !important; margin: 0 !important; padding: 0 !important;
}}
section[data-testid="stSidebar"] div[data-testid="stSidebarNav"] li {{
    list-style: none !important; margin: 0 !important;
}}
section[data-testid="stSidebar"] a {{
    display: inline-flex !important; align-items: center !important; gap: 6px !important;
    padding: 6px 14px !important; border-radius: 8px !important; margin: 0 !important;
    font-size: 13px !important; font-weight: 500 !important;
    color: rgba(255,255,255,0.80) !important; text-decoration: none !important;
    white-space: nowrap !important; transition: all 0.15s !important;
}}
section[data-testid="stSidebar"] a:hover {{
    background: {t['nav_hover']} !important; color: #fff !important;
}}
section[data-testid="stSidebar"] a[aria-current="page"] {{
    background: {t['nav_active']} !important; color: #fff !important; font-weight: 600 !important;
}}

/* Hide sidebar header, collapse button, footer */
section[data-testid="stSidebar"] [data-testid="stSidebarCollapsedControl"] {{ display: none !important; }}
section[data-testid="stSidebar"] [data-testid="stSidebarHeader"] {{ display: none !important; }}
[data-testid="collapsedControl"] {{ display: none !important; }}

/* Push content down to make space for nav */
.stApp > header {{ display: none !important; }}
.block-container {{ padding-top: 72px !important; padding-bottom: 2rem; max-width: 1280px; }}

h1 {{ font-size: 26px; font-weight: 800; letter-spacing: -0.02em; }}
h2 {{ font-size: 20px; font-weight: 700; letter-spacing: -0.01em; }}
h3 {{ font-size: 16px; font-weight: 600; }}
hr {{ border-color: {t['border']}; }}

/* ── CARDS ── */
div[data-testid="stVerticalBlockBorderWrapper"] {{
    background: {t['bg_card']}; border: 1px solid {t['border']}; border-radius: 16px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04); padding: 20px 22px !important; margin-bottom: 16px;
    transition: box-shadow 0.2s ease;
}}
div[data-testid="stVerticalBlockBorderWrapper"]:hover {{ box-shadow: 0 4px 16px rgba(37,99,235,0.08); }}
div[data-testid="stVerticalBlockBorderWrapper"] div[data-testid="stVerticalBlockBorderWrapper"] {{
    box-shadow: none !important; margin-bottom: 0; transform: none;
}}

div[data-testid="stMetric"] {{
    background: {t['bg_card']}; border: 1px solid {t['border']}; border-radius: 16px;
    padding: 22px 20px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    transition: box-shadow 0.2s ease;
}}
div[data-testid="stMetric"]:hover {{ box-shadow: 0 4px 16px rgba(37,99,235,0.08); }}
div[data-testid="stMetricLabel"] {{ font-weight: 600; font-size: 12.5px; color: {t['text_soft']} !important; justify-content: center; }}
div[data-testid="stMetricLabel"] p {{ color: {t['text_soft']} !important; }}
div[data-testid="stMetricValue"] {{ color: {t['text']} !important; font-weight: 900; font-size: 2rem !important; justify-content: center; }}
div[data-testid="stMetricValue"] > div {{ color: {t['text']} !important; }}
div[data-testid="stMetricDelta"] {{ justify-content: center; }}

.stMarkdown {{ color: {t['text']} !important; }}
.stMarkdown .stCaptionContainer, .stMarkdown small, .stMarkdown caption {{ color: {t['text_soft']} !important; }}
[data-testid="stCaptionContainer"] {{ color: {t['text_soft']} !important; }}
[data-testid="stCaptionContainer"] p {{ color: {t['text_soft']} !important; }}

input, textarea, .stTextInput > div > div > input {{
    color: {t['text']} !important; background-color: {t['bg_card']} !important;
    border-color: {t['border']} !important;
}}
.stSelectbox div[data-baseweb="select"] > div, .stMultiSelect div[data-baseweb="select"] > div {{
    background-color: {t['bg_card']} !important; border-color: {t['border']} !important;
}}

/* ── TYPOGRAPHY ── */
.page-eyebrow {{ font-size: 12px; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; color: {t['primary']}; margin-bottom: 4px; }}
.page-title {{ font-size: 30px; font-weight: 900; line-height: 1.15; margin: 0; color: {t['text']}; }}
.page-subtitle {{ font-size: 14px; color: {t['text_soft']}; margin-top: 4px; }}

.section-label {{ font-size: 11px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: {t['primary']}; margin-bottom: 2px; }}
.section-title {{ font-size: 17px; font-weight: 800; margin: 0; color: {t['text']}; }}
.section-desc {{ font-size: 12.5px; color: {t['text_soft']}; margin-bottom: 12px; }}

.stat-card {{
    background: {t['bg_card']}; border: 1px solid {t['border']}; border-radius: 16px;
    padding: 22px 20px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    display: flex; flex-direction: column; justify-content: center; min-height: 160px;
    transition: box-shadow 0.2s ease;
}}
.stat-card:hover {{ box-shadow: 0 4px 16px rgba(37,99,235,0.10); }}
.stat-card-label {{ font-size: 12.5px; font-weight: 600; color: {t['text_soft']}; margin-bottom: 6px; }}
.stat-card-value {{ font-size: 1.9rem; font-weight: 900; line-height: 1.25; color: {t['text']}; }}
.stat-card-delta {{
    display: inline-flex; align-items: center; gap: 4px; align-self: center;
    margin-top: 8px; font-size: 12px; font-weight: 700; padding: 3px 10px; border-radius: 6px;
}}
.stat-card-delta--up::before {{ content: '\\25B2'; font-size: 10px; }}
.stat-card-delta--down::before {{ content: '\\25BC'; font-size: 10px; }}

.note-box, .warning-box, .info-box, .muted-box {{
    border-radius: 10px; padding: 11px 15px; font-size: 13px; margin: 4px 0 14px 0; line-height: 1.5; color: {t['text']} !important;
}}
.note-box {{ background: {t['note_bg']}; border: 1px solid {t['note_border']}; border-left: 3px solid {t['warning']}; }}
.warning-box {{ background: {t['warn_bg']}; border: 1px solid {t['warn_border']}; border-left: 3px solid {t['danger']}; }}
.info-box {{ background: {t['info_bg']}; border: 1px solid {t['info_border']}; border-left: 3px solid {t['primary']}; }}
.muted-box {{ background: {t['muted_bg']}; border: 1px solid {t['muted_border']}; border-left: 3px solid {t['text_soft']}; }}

.tier-badge {{
    display: inline-block; font-size: 11px; font-weight: 700; padding: 3px 10px; border-radius: 999px; color: #fff;
}}
.badge {{ display: inline-flex; align-items: center; gap: 4px; font-size: 11px; font-weight: 700; letter-spacing: 0.04em; padding: 3px 10px; border-radius: 999px; }}
.badge--baik {{ background: rgba(37,99,235,0.10); color: {t['iku_baik']}; border: 1px solid rgba(37,99,235,0.25); }}
.badge--sedang {{ background: rgba(245,158,11,0.10); color: {t['iku_sedang']}; border: 1px solid rgba(245,158,11,0.25); }}
.badge--kurang {{ background: rgba(220,38,38,0.10); color: {t['iku_kurang']}; border: 1px solid rgba(220,38,38,0.25); }}

.table-caption {{ font-size: 13px; font-weight: 700; margin-bottom: 6px; display: flex; align-items: center; gap: 8px; }}
.table-caption .dot {{ width: 7px; height: 7px; border-radius: 50%; display: inline-block; background: {t['primary']}; }}
.df-table-wrap {{ width: 100%; overflow: auto; border: 1px solid {t['border']}; border-radius: 12px; margin: 4px 0 10px 0; }}
table.df-table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
table.df-table thead th {{
    position: sticky; top: 0; z-index: 1; background: {t['bg']};
    color: {t['text_soft']}; font-weight: 700; font-size: 11px; text-transform: uppercase;
    letter-spacing: 0.05em; text-align: center; padding: 10px 10px; border-bottom: 1px solid {t['border']};
}}
table.df-table tbody td {{ padding: 8px 10px; color: {t['text']}; border-bottom: 1px solid {t['border']}; }}
table.df-table td.align-kanan {{ text-align: right; font-variant-numeric: tabular-nums; }}
table.df-table td.align-kiri {{ text-align: left; }}
table.df-table td.align-tengah {{ text-align: center; }}
table.df-table tbody tr:last-child td {{ border-bottom: none; }}
table.df-table tbody tr:nth-child(even) {{ background: rgba(37,99,235,0.03); }}
table.df-table tbody tr:hover {{ background: rgba(37,99,235,0.06); }}

.rekom-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 6px; }}
.rekom-card {{
    border-radius: 14px; padding: 18px 20px; background: {t['bg_card']};
    border: 1px solid {t['border']}; box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    transition: box-shadow 0.2s ease; position: relative; overflow: hidden;
}}
.rekom-card::before {{ content: ''; position: absolute; top: 0; left: 0; width: 4px; height: 100%; border-radius: 4px 0 0 4px; }}
.rekom-card:hover {{ box-shadow: 0 6px 20px rgba(37,99,235,0.09); }}
.rekom-card-top {{ display: flex; align-items: center; gap: 10px; margin-bottom: 10px; }}
.rekom-card-glyph {{ display: inline-flex; align-items: center; justify-content: center; width: 24px; height: 24px; border-radius: 8px; font-size: 12px; font-weight: 800; color: #fff; flex-shrink: 0; }}
.rekom-card-tag {{ font-size: 10px; font-weight: 800; letter-spacing: 0.08em; text-transform: uppercase; }}
.rekom-card-judul {{ font-size: 14.5px; font-weight: 700; margin-bottom: 8px; line-height: 1.35; }}
.rekom-card-isi {{ font-size: 13px; color: {t['text_soft']}; line-height: 1.55; }}
.rekom-card-isi strong {{ color: {t['text']}; }}
.rekom-card--danger {{ border-left-color: {t['danger']}; }} .rekom-card--danger::before {{ background: {t['danger']}; }}
.rekom-card--danger .rekom-card-glyph {{ background: rgba(239,68,68,0.15); color: {t['danger']}; }}
.rekom-card--danger .rekom-card-tag {{ color: {t['danger']}; }}
.rekom-card--warning {{ border-left-color: {t['warning']}; }} .rekom-card--warning::before {{ background: {t['warning']}; }}
.rekom-card--warning .rekom-card-glyph {{ background: rgba(245,158,11,0.15); color: {t['warning']}; }}
.rekom-card--warning .rekom-card-tag {{ color: {t['warning']}; }}
.rekom-card--primary {{ border-left-color: {t['primary']}; }} .rekom-card--primary::before {{ background: {t['primary']}; }}
.rekom-card--primary .rekom-card-glyph {{ background: rgba(37,99,235,0.12); color: {t['primary']}; }}
.rekom-card--primary .rekom-card-tag {{ color: {t['primary']}; }}
.rekom-card--muted {{ border-left-color: {t['text_soft']}; }} .rekom-card--muted::before {{ background: {t['text_soft']}; }}
.rekom-card--muted .rekom-card-glyph {{ background: rgba(100,116,139,0.12); color: {t['text_soft']}; }}
.rekom-card--muted .rekom-card-tag {{ color: {t['text_soft']}; }}
@media (max-width: 900px) {{ .rekom-grid {{ grid-template-columns: 1fr; }} }}

a[data-testid="stPageLink"] {{ font-size: 13px !important; font-weight: 600 !important; color: {t['primary']} !important; }}
a[data-testid="stPageLink"]:hover {{ opacity: 0.8; }}
.nav-card {{ display: flex; align-items: baseline; gap: 10px; }}
.nav-card-no {{ font-size: 12px; font-weight: 800; color: {t['primary']}; letter-spacing: 0.03em; }}
.nav-card-title {{ font-size: 15px; font-weight: 700; }}

div[data-testid="stDownloadButton"] > button {{
    border-radius: 8px; border: 1px solid {t['border']}; color: {t['text_soft']};
    font-weight: 600; font-size: 12px; padding: 4px 12px; background: {t['bg_card']};
}}
div[data-testid="stDownloadButton"] > button:hover {{ border-color: {t['primary']}; color: {t['primary']}; }}

/* ── INFO-ROW (panel ringkasan) ── */
.info-row {{
    display: flex; align-items: center; gap: 12px; padding: 10px 0;
    border-bottom: 1px solid {t['border']};
}}
.info-row:last-child {{ border-bottom: none; }}
.info-row-icon {{
    width: 36px; height: 36px; border-radius: 10px; background: {t['info_icon_bg']};
    display: flex; align-items: center; justify-content: center;
    font-size: 16px; color: {t['info_icon_fg']}; flex-shrink: 0;
}}
.info-row-body {{ flex: 1; }}
.info-row-label {{ font-size: 11px; font-weight: 600; color: {t['text_soft']}; text-transform: uppercase; letter-spacing: 0.05em; }}
.info-row-value {{ font-size: 16px; font-weight: 700; color: {t['text']}; }}

/* ── STATUS BADGES (MET / NOT MET) ── */
.status-badge {{
    display: inline-flex; align-items: center; gap: 5px;
    font-size: 11px; font-weight: 700; padding: 4px 10px; border-radius: 6px;
}}
.status-badge--met {{ background: rgba(16,185,129,0.10); color: #059669; border: 1px solid rgba(16,185,129,0.25); }}
.status-badge--notmet {{ background: rgba(239,68,68,0.10); color: #DC2626; border: 1px solid rgba(239,68,68,0.25); }}
.status-badge--met::before {{ content: '\\2713'; font-size: 10px; }}
.status-badge--notmet::before {{ content: '\\2717'; font-size: 10px; }}

/* ── KPI RING CONTAINER ── */
.kpi-ring {{ text-align: center; padding: 8px 0; }}
.kpi-ring-label {{ font-size: 11px; font-weight: 700; color: {t['text_soft']}; text-transform: uppercase; letter-spacing: 0.05em; margin-top: -6px; }}

/* ── SUMMARY PANEL CARD ── */
.summary-panel {{
    background: {t['bg_card']}; border: 1px solid {t['border']}; border-radius: 16px;
    padding: 20px 22px; box-shadow: 0 1px 3px rgba(0,0,0,0.04);
}}
.summary-panel-title {{ font-size: 16px; font-weight: 800; color: {t['text']}; margin-bottom: 4px; }}
.summary-panel-subtitle {{ font-size: 12px; color: {t['text_soft']}; margin-bottom: 14px; }}

@media (max-width: 768px) {{
    section[data-testid="stSidebar"] a {{ padding: 4px 8px !important; font-size: 11px !important; }}
    div[data-testid="stHorizontalBlock"] {{ flex-wrap: wrap !important; }}
    div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {{ min-width: 50% !important; flex: 0 0 50% !important; }}
    .df-table-wrap {{ -webkit-overflow-scrolling: touch; }}
}}
@media (max-width: 480px) {{
    div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {{ min-width: 100% !important; flex: 0 0 100% !important; }}
}}
</style>""", unsafe_allow_html=True)

def page_header(eyebrow: str, title: str, subtitle: str = ""):
    st.markdown(f"""<div class="page-eyebrow">{eyebrow}</div><p class="page-title">{title}</p><div class="page-subtitle">{subtitle}</div>""", unsafe_allow_html=True)
    st.markdown("")

def section_label(label: str, title: str, desc: str = None):
    st.markdown(f"""<div class="section-label">{label}</div><div class="section-title">{title}</div>{f'<div class="section-desc">{desc}</div>' if desc else ''}""", unsafe_allow_html=True)

def judul_tabel(teks: str):
    st.markdown(f'<div class="table-caption"><span class="dot"></span>{teks}</div>', unsafe_allow_html=True)

def tombol_unduh_csv(df: pd.DataFrame, nama_file: str, label: str = "Unduh CSV", key: str = None):
    buf = io.StringIO(); df.to_csv(buf, index=False)
    st.download_button(label=label, data="\ufeff"+buf.getvalue(), file_name=nama_file, mime="text/csv", key=key)

def _fmt(v, j):
    if pd.isna(v): return '<span style="color:#9CA3AF;font-style:italic;">\u2014</span>'
    if isinstance(v,bool): return "Ya" if v else "Tidak"
    if j=="persen": return f"{v:,.2f}%"
    if j=="rupiah": return "Rp "+f"{v:,.0f}".replace(",",".")
    if j=="angka": return f"{v:,.0f}".replace(",",".") if float(v).is_integer() else f"{v:,.2f}"
    return str(v)

def tabel_rapi(df: pd.DataFrame, kolom: list = None, height: int = None):
    tampil = [c for c in (kolom or df.columns) if c not in config.KOLOM_TERSEMBUNYI]
    th = "<tr>"+"".join(f'<th>{_h.escape(config.LABEL_KOLOM.get(k,k))}</th>' for k in tampil)+"</tr>"
    rows = []
    for _,r in df[tampil].iterrows():
        cells = []
        for k in tampil:
            j=config.FORMAT_KOLOM.get(k,"teks"); v=_fmt(r[k],j)
            a="align-kanan" if j in ("persen","rupiah","angka") else "align-kiri"
            cells.append(f'<td class="{a}">{v}</td>')
        rows.append("<tr>"+"".join(cells)+"</tr>")
    ss = f'style="max-height:{height}px;"' if height else ""
    st.markdown(f'<div class="df-table-wrap" {ss}><table class="df-table"><thead>{th}</thead><tbody>{"".join(rows)}</tbody></table></div>', unsafe_allow_html=True)

def stat_card(label: str, value: str, delta: str = None, delta_positif: bool = True, help_text: str = None, warna: str = None):
    t = get_theme()
    dh = ""
    if delta:
        w = t['success'] if delta_positif else t['danger']
        bg = "rgba(16,185,129,0.08)" if delta_positif else "rgba(239,68,68,0.08)"
        arah = "up" if delta_positif else "down"
        dh = f'<div class="stat-card-delta stat-card-delta--{arah}" style="color:{w};background:{bg};">{delta}</div>'
    ta = f' title="{help_text}"' if help_text else ""
    vs = f'style="color:{warna};"' if warna else ""
    st.markdown(f'<div class="stat-card"{ta}><div class="stat-card-label">{label}</div><div class="stat-card-value" {vs}>{value}</div>{dh}</div>', unsafe_allow_html=True)

def kategori_badge_html(kategori: str) -> str:
    if pd.isna(kategori): return '<span style="color:#9CA3AF;font-style:italic;">\u2014</span>'
    c = get_iku_colors().get(kategori, "#6B7280")
    return f'<span class="tier-badge" style="background:{c}">{kategori}</span>'

def guard_data_loaded():
    if "data" not in st.session_state:
        st.warning("Silakan buka halaman **Beranda** terlebih dahulu agar data termuat.")
        st.stop()
    return st.session_state["data"]

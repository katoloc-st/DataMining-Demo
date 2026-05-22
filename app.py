import streamlit as st
from style import inject_css

st.set_page_config(
    page_title="Khai Thác Dữ Liệu — Demo",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()

# ── Navigation ────────────────────────────────────────────────
PAGES = {
    "⌂ Trang Chủ":              "page_home",
    "⚙︎ Tiền Xử Lý Dữ Liệu":    "page_preprocessing",
    "◈ Luật Kết Hợp":           "page_apriori",
    "⊟ Tập Thô":                "page_rough_sets",
    "∑ Naive Bayes":             "page_naive_bayes",
    "⊳ Cây Quyết Định":         "page_decision_tree",
    "◎ Gom Cụm":                "page_kmeans",
    "⊙ Mạng Kohonen":           "page_kohonen",
}

with st.sidebar:
    st.markdown("""
<div class="dm-brand">
    <div class="dm-brand-logo">
        <svg width="38" height="38" viewBox="0 0 38 38" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect width="38" height="38" rx="9" fill="#1A56DB"/>
            <circle cx="11" cy="27" r="3.5" fill="white"/>
            <circle cx="19" cy="15" r="3.5" fill="white"/>
            <circle cx="28" cy="21" r="3.5" fill="white"/>
            <circle cx="15" cy="9"  r="2.2" fill="rgba(255,255,255,0.55)"/>
            <line x1="11" y1="27" x2="19" y2="15" stroke="white" stroke-width="1.4" stroke-opacity="0.45"/>
            <line x1="19" y1="15" x2="28" y2="21" stroke="white" stroke-width="1.4" stroke-opacity="0.45"/>
            <line x1="15" y1="9"  x2="19" y2="15" stroke="white" stroke-width="1.4" stroke-opacity="0.3"/>
        </svg>
    </div>
    <div class="dm-brand-text">
        <div class="dm-brand-title">Khai Th&#225;c D&#7919; Li&#7879;u</div>
        <div class="dm-brand-sub">GV: Th&#7847;y Mai Xu&#226;n H&#249;ng</div>
    </div>
</div>
<div class="dm-sidebar-divider"></div>
""", unsafe_allow_html=True)
    selected = st.radio("nav", list(PAGES.keys()), label_visibility="collapsed")

# ── Load & run page ───────────────────────────────────────────
module_name = PAGES[selected]
import importlib
module = importlib.import_module(module_name)
module.show()

"""Sidebar navigation and theme controls."""
import streamlit as st

MENU_DASHBOARD, MENU_BETON, MENU_INVENTORY, MENU_BIAYA, MENU_ADMIN = "dashboard", "beton", "inventory", "biaya", "admin"


def _pilih(menu: str) -> None:
    st.session_state["menu"] = menu


def _toggle_tema():
    st.session_state["mdb_theme"] = "dark" if st.session_state.get("mdb_theme", "light") == "light" else "light"


def _tombol(menu: str, label: str, aktif: str) -> None:
    st.button(label, key=f"nav_{menu}", on_click=_pilih, args=(menu,), type="primary" if aktif == menu else "secondary")


def navigasi_sidebar(admin: bool = False, jumlah_permintaan: int = 0) -> str:
    aktif = st.session_state.get("menu", MENU_DASHBOARD)
    if aktif == MENU_ADMIN and not admin:
        aktif = MENU_DASHBOARD
    with st.sidebar:
        st.markdown('<div class="app-brand"><div class="mark">M</div><div><div class="brand-title">Mixkonkret</div><div class="brand-sub">CONCRETE ENGINEERING</div></div></div>', unsafe_allow_html=True)
        st.markdown('<div class="nav-judul">Beranda</div>', unsafe_allow_html=True)
        _tombol(MENU_DASHBOARD, "⌂  Dashboard", aktif)
        st.markdown('<div class="nav-judul">Perencanaan</div>', unsafe_allow_html=True)
        _tombol(MENU_BETON, "▦  Mix Design Beton", aktif)
        st.markdown('<div class="nav-judul">Manajemen</div>', unsafe_allow_html=True)
        _tombol(MENU_INVENTORY, "▣  Inventori Material", aktif)
        _tombol(MENU_BIAYA, "▤  Estimasi Biaya", aktif)
        if admin:
            st.markdown('<div class="nav-judul">Sistem</div>', unsafe_allow_html=True)
            _tombol(MENU_ADMIN, "⚙  Admin & Diagnostik" + (f" · {jumlah_permintaan}" if jumlah_permintaan else ""), aktif)
        st.markdown('<div class="nav-judul">Tampilan</div>', unsafe_allow_html=True)
        st.button("☀  Terang  /  ☾  Gelap", key="nav_theme_toggle", on_click=_toggle_tema, type="secondary")
        st.caption("Klik tombol untuk berganti tema.")
        st.divider()
    return aktif

"""Mix Design Beton - engineering planning and laboratory workspace."""
import streamlit as st

from standards import aci, sni
from utils import auth
from ui.admin import tampilkan_panel_admin
from ui.dashboard import tampilkan_dashboard
from ui.halaman_beton import halaman_beton
from ui.login import gerbang_login, tombol_logout
from ui.header import input_kop_sidebar, tampilkan_kop
from ui.proyek_ui import sidebar_proyek
from ui.navigasi import MENU_ADMIN, MENU_BETON, MENU_BIAYA, MENU_DASHBOARD, MENU_INVENTORY, navigasi_sidebar
from ui.tab_biaya import tampilkan_tab_biaya
from ui.tab_inventory import tampilkan_tab_inventory
from ui.theme import terapkan_tema

st.set_page_config(page_title="Mixkonkret | Concrete Engineering", page_icon="🧱", layout="wide")
terapkan_tema()
pengguna = gerbang_login()

STANDAR = {"Standar SNI (03-2834-2000) - konvensional": sni, "Standar ACI 211.1 - boleh admixture": aci}
admin = auth.adalah_admin(pengguna)
menu = navigasi_sidebar(admin, auth.jumlah_permintaan() if admin else 0)
# Standar untuk halaman Beton dipilih hanya melalui dropdown di tab Mix Design.
# Tidak ada lagi radio button standar di sidebar.
if menu == MENU_BETON:
    nama_standar = st.session_state.get("standar_mixdesign", list(STANDAR)[0])
else:
    nama_standar = st.session_state.get(
        "standar_mixdesign",
        st.session_state.get("v:standar", list(STANDAR)[0]),
    )
if nama_standar not in STANDAR:
    nama_standar = list(STANDAR)[0]
modul = STANDAR[nama_standar]

kop = input_kop_sidebar()
sidebar_proyek(kop["no_dokumen"].replace("/", "-"))
tombol_logout(pengguna)
if menu == MENU_DASHBOARD:
    tampilkan_dashboard(modul.NAMA)
else:
    tampilkan_kop(kop, modul.NAMA)
    if menu == MENU_BETON:
        halaman_beton(modul, kop)
    elif menu == MENU_INVENTORY:
        tampilkan_tab_inventory()
    elif menu == MENU_BIAYA:
        tampilkan_tab_biaya()
    elif menu == MENU_ADMIN and admin:
        tampilkan_panel_admin(pengguna)

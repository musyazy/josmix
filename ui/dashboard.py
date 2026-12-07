"""Dashboard home page inspired by user's Mixkonkret reference design."""
import streamlit as st
from ui.navigasi import MENU_BETON, MENU_INVENTORY, MENU_BIAYA, _pilih


def tampilkan_dashboard(standar_aktif: str):
    st.markdown(f'<div class="dash-topline"><strong>Beranda</strong><span>Standar aktif: {standar_aktif}</span></div>', unsafe_allow_html=True)
    st.markdown('''<div class="dash-hero"><div class="kicker">CONCRETE ENGINEERING PLATFORM</div><div class="hero-title">Rancang, analisis, dan evaluasi campuran beton dalam satu platform.</div><div class="hero-copy">Dari data pengujian agregat hingga laporan resmi; perhitungan SNI dan ACI, pemeriksaan mutu otomatis, serta pengelolaan material dan biaya.</div><div class="hero-art"><div class="tower t1"></div><div class="tower t2"></div><div class="tower t3"></div><div class="crane"></div></div></div>''', unsafe_allow_html=True)
    st.markdown("### Fitur utama")
    features = [
        ("▦", "Mix Design", "Hitung kebutuhan semen, air, pasir, dan kerikil per m³ menurut SNI atau ACI 211.1.", "mix"),
        ("⚗", "Pengujian Agregat", "Input data laboratorium, analisa saringan, dan cek gradasi dengan status otomatis.", "lab"),
        ("⌁", "Analisis & Grafik", "Kurva gradasi, FAS terhadap kuat tekan, prediksi umur dini, dan trial mix.", "analysis"),
        ("▤", "Laporan & CoA", "Laporan dan Certificate of Analysis untuk dokumentasi dan cetak.", "reports"),
    ]
    cols = st.columns(4, gap="medium")
    for col, (icon, title, copy, key) in zip(cols, features):
        with col:
            st.markdown(f'<div class="dash-feature"><div class="feature-icon">{icon}</div><div class="feature-title">{title}</div><div class="feature-copy">{copy}</div></div>', unsafe_allow_html=True)
            st.button("Buka →", key=f"dash_{key}", on_click=_pilih, args=(MENU_BETON,), type="secondary", use_container_width=True)
    st.markdown("### Alur kerja singkat")
    st.markdown('''<div class="dash-workflow"><div class="dash-step"><div class="n">1</div><div class="step-title">Atur identitas</div><div class="step-copy">Kop surat dan proyek</div></div><div class="dash-step"><div class="n">2</div><div class="step-title">Isi data lab</div><div class="step-copy">Agregat halus dan kasar</div></div><div class="dash-step"><div class="n">3</div><div class="step-title">Hitung mix design</div><div class="step-copy">Periksa status mutu</div></div><div class="dash-step"><div class="n">4</div><div class="step-title">Terbitkan dokumen</div><div class="step-copy">Laporan dan CoA</div></div></div>''', unsafe_allow_html=True)
    st.markdown("### Akses manajemen")
    c = st.columns(2)
    with c[0]: st.button("📦  Buka Inventori Material", key="dash_inventory", on_click=_pilih, args=(MENU_INVENTORY,), use_container_width=True)
    with c[1]: st.button("💰  Buka Estimasi Biaya", key="dash_cost", on_click=_pilih, args=(MENU_BIAYA,), use_container_width=True)

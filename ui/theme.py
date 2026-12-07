"""Tema visual Mix Design Beton: light/dark, navy, biru engineering, aksen kuning."""
import streamlit as st

_LIGHT = {
    "bg": "#F2F5FA", "surface": "#FFFFFF", "surface2": "#E9EFF8", "border": "#D9E2EF",
    "text": "#15243A", "muted": "#5B6F8D", "navy": "#0D2340", "navy2": "#173B68",
    "blue": "#2866A8", "gold": "#F4B400", "gold_soft": "#FFF2C5", "green": "#16805D",
}
_DARK = {
    "bg": "#0B1422", "surface": "#111E30", "surface2": "#182A42", "border": "#2A3D57",
    "text": "#EAF1FA", "muted": "#A0B2C9", "navy": "#07172B", "navy2": "#12345A",
    "blue": "#4F9DE0", "gold": "#F5B800", "gold_soft": "#3B321A", "green": "#36B987",
}

CSS = r"""
<style>
:root {--bg:@@BG@@;--surface:@@SURFACE@@;--surface2:@@SURFACE2@@;--border:@@BORDER@@;--text:@@TEXT@@;--muted:@@MUTED@@;--navy:@@NAVY@@;--navy2:@@NAVY2@@;--blue:@@BLUE@@;--gold:@@GOLD@@;--gold-soft:@@GOLDSOFT@@;--green:@@GREEN@@;--radius:16px;}
.stApp {background:var(--bg)!important;color:var(--text)!important;}
[data-testid="stHeader"] {background:transparent;}
[data-testid="stSidebar"] {background:linear-gradient(180deg,#0A1C34 0%,#0D2340 100%)!important;border-right:1px solid #1C3553!important;}
[data-testid="stSidebar"] > div:first-child {padding-top:1rem;}
.block-container,[data-testid="stMainBlockContainer"] {max-width:1540px;padding-top:1.15rem;padding-left:2.15rem;padding-right:2.15rem;}
[data-testid="stCaptionContainer"],.stCaption {color:var(--muted)!important;}
[data-testid="stMarkdownContainer"] p {line-height:1.58;color:var(--text);}
h1,h2,h3,h4,h5 {color:var(--text)!important;letter-spacing:.005em;}
hr {border-color:var(--border)!important;opacity:.75;}
/* Sidebar branding and controls */
.app-brand {display:flex;align-items:center;gap:11px;padding:7px 4px 18px;}
.app-brand .mark {display:grid;place-items:center;width:42px;height:42px;border-radius:12px;background:var(--gold);color:#10243D;font-size:1.2rem;font-weight:900;border:0;}
.app-brand .brand-title {font-size:1.05rem;font-weight:850;color:#F4F7FB;line-height:1.15;}
.app-brand .brand-sub {font-size:.62rem;color:#9CB1CA;letter-spacing:.14em;margin-top:4px;}
.nav-judul {font-size:.66rem;font-weight:800;letter-spacing:.13em;text-transform:uppercase;color:#7189A8;margin:15px 0 6px 2px;}
[data-testid="stSidebar"] .stButton>button {width:100%;justify-content:flex-start;text-align:left;border-radius:10px;padding:.56rem .76rem;min-height:2.35rem;font-weight:600;font-size:.88rem;border:1px solid transparent!important;}
[data-testid="stSidebar"] .stButton>button[kind="primary"] {background:#17365D!important;color:#F5F8FC!important;border-left:3px solid var(--gold)!important;box-shadow:none!important;}
[data-testid="stSidebar"] .stButton>button[kind="secondary"] {background:transparent!important;color:#D7E3F1!important;}
[data-testid="stSidebar"] .stButton>button[kind="secondary"] *,[data-testid="stSidebar"] .stButton>button[kind="secondary"] p,[data-testid="stSidebar"] .stButton>button[kind="secondary"] span {color:#D7E3F1!important;opacity:1!important;}
[data-testid="stSidebar"] .stButton>button[kind="secondary"]:hover {background:#17365D!important;color:#FFFFFF!important;border-color:#355C85!important;}
[data-testid="stSidebar"] .stButton>button[kind="secondary"]:hover * {color:#FFFFFF!important;opacity:1!important;}
[data-testid="stSidebar"] .stButton>button[kind="primary"] *,[data-testid="stSidebar"] .stButton>button[kind="primary"] span {color:#F7FAFD!important;opacity:1!important;}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {color:#C8D8EA!important;}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {color:#9FB5CF!important;}
[data-testid="stSidebar"] [data-testid="stRadio"] label * {color:#D7E3F1!important;opacity:1!important;}
[data-testid="stSidebar"] [data-testid="stRadio"] label {color:#CBD7E7!important;}
.sidebar-theme-box {background:#142C49;border:1px solid #223D5E;border-radius:12px;padding:6px;}
/* Buttons, input widgets */
.stButton>button,[data-testid="stDownloadButton"] button {border-radius:10px!important;border:1px solid var(--border)!important;min-height:2.42rem;transition:all .15s ease;font-weight:650;}
.stButton>button[kind="primary"] {background:var(--gold)!important;color:#172A43!important;border-color:var(--gold)!important;font-weight:800!important;box-shadow:0 4px 12px rgba(244,180,0,.16);}
.stButton>button[kind="secondary"],[data-testid="stDownloadButton"] button {background:var(--surface)!important;color:var(--text)!important;}
.stButton>button:hover {border-color:var(--blue)!important;transform:translateY(-1px);}
[data-testid="stTextInput"] input,[data-testid="stNumberInput"] input,[data-testid="stDateInput"] input,[data-testid="stTextArea"] textarea {background:var(--surface)!important;border:1px solid var(--border)!important;border-radius:9px!important;color:var(--text)!important;}
[data-testid="stSelectbox"] div[data-baseweb="select"]>div,[data-testid="stMultiSelect"] div[data-baseweb="select"]>div {background:var(--surface)!important;border:1px solid var(--border)!important;border-radius:9px!important;color:var(--text)!important;}
[data-testid="stRadio"] label,[data-testid="stCheckbox"] label {font-size:.91rem;color:var(--text)!important;}
[data-testid="stWidgetLabel"] *,[data-testid="stLabel"] *,label {color:var(--text)!important;}
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] *,[data-testid="stSidebar"] label {color:#D7E3F1!important;}
[data-testid="stAlert"] * {color:inherit;}
/* Containers, metrics, tabs, tables */
[data-testid="stVerticalBlockBorderWrapper"] {background:var(--surface)!important;border:1px solid var(--border)!important;border-radius:14px!important;padding:9px 13px;box-shadow:0 3px 15px rgba(12,34,62,.045);}
[data-testid="stVerticalBlockBorderWrapper"] h4,[data-testid="stVerticalBlockBorderWrapper"] h5 {margin:.2rem 0 .55rem;}
[data-testid="stMetric"] {background:var(--surface2)!important;border:1px solid var(--border)!important;padding:11px 13px;border-radius:12px!important;}
[data-testid="stMetricLabel"] {color:var(--muted)!important;}
[data-testid="stMetricValue"] {font-size:1.25rem;color:var(--text)!important;}
.stTabs [data-baseweb="tab-list"] {gap:4px;border-bottom:1px solid var(--border);overflow-x:auto;scrollbar-width:thin;padding-bottom:4px;}
.stTabs button[data-baseweb="tab"] {white-space:nowrap;font-weight:650;color:var(--muted)!important;background:transparent;border-radius:9px 9px 0 0;padding:9px 12px;}
.stTabs button[data-baseweb="tab"][aria-selected="true"] {color:var(--blue)!important;background:var(--surface2)!important;}
.stTabs [data-baseweb="tab-highlight"] {background:var(--gold)!important;}
[data-testid="stDataFrame"], [data-testid="stTable"] {border:1px solid var(--border);border-radius:10px;overflow:hidden;}
/* Headers and page cards */
.page-intro {display:flex;align-items:center;gap:13px;padding:13px 16px;margin:4px 0 15px;border:1px solid var(--border);border-radius:14px;background:var(--surface);}
.page-intro .icon {width:43px;height:43px;display:grid;place-items:center;border-radius:12px;background:var(--gold-soft);border:1px solid var(--border);font-size:1.25rem;}
.page-intro .heading {font-size:1.23rem;font-weight:850;color:var(--text);line-height:1.2;}
.page-intro .desc {font-size:.82rem;color:var(--muted);margin-top:3px;}
.kop {background:linear-gradient(110deg,#102D53,#164E78 62%,#163B5B);color:#fff;padding:18px 24px;border-radius:15px 15px 0 0;text-align:center;border:1px solid #28435e;border-bottom:3px solid var(--gold);}
.kop .nama {font-size:1.35rem;font-weight:850;letter-spacing:.035em;}
.kop .divisi {font-size:.86rem;font-weight:650;letter-spacing:.05em;margin-top:3px;color:#DCEBFA;}
.kop .alamat {font-size:.75rem;color:#BBD1E5;margin-top:5px;}
.kop-meta {width:100%;border-collapse:separate;border-spacing:0;margin-bottom:16px;font-size:.82rem;background:var(--surface);border:1px solid var(--border);border-radius:0 0 13px 13px;overflow:hidden;}
.kop-meta td {border-right:1px solid var(--border);border-bottom:1px solid var(--border);padding:8px 11px;color:var(--text);}
.kop-meta tr:last-child td {border-bottom:0;}.kop-meta td:last-child {border-right:0;}.kop-meta td.k {font-weight:700;width:14%;background:var(--surface2);color:var(--muted);}
.badge {display:inline-block;padding:2px 9px;border-radius:999px;font-size:.7rem;font-weight:750;letter-spacing:.04em;border:1px solid transparent;white-space:nowrap;}
.badge.ok {background:rgba(16,185,129,.12);color:#16805D;border-color:rgba(16,185,129,.35);}.badge.warn {background:rgba(245,158,11,.13);color:#9A6700;border-color:rgba(245,158,11,.35);}.badge.error {background:rgba(239,68,68,.13);color:#C23A3A;border-color:rgba(239,68,68,.35);}.badge.info {background:rgba(41,119,185,.12);color:var(--blue);border-color:rgba(41,119,185,.35);}
.tbl-wrap {overflow-x:auto;border:1px solid var(--border);border-radius:10px;margin:4px 0 10px;}.tbl {width:100%;border-collapse:collapse;font-size:.84rem;}.tbl th {background:var(--surface2);color:var(--muted);text-align:left;padding:8px 11px;border-bottom:1px solid var(--border);font-weight:700;}.tbl td {padding:7px 11px;border-bottom:1px solid var(--border);color:var(--text);}.tbl tr:last-child td {border-bottom:0;}.tbl tr:hover td {background:rgba(41,119,185,.035);}
/* Dashboard */
.dash-topline {display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 16px;margin-bottom:12px;color:var(--muted);font-size:.82rem;} .dash-topline span {margin-left:auto;text-align:right;max-width:100%;white-space:normal;} @media(max-width:760px){.dash-topline span{margin-left:0;width:100%;text-align:left;}}
.dash-hero {position:relative;overflow:hidden;min-height:315px;padding:34px 32px;border-radius:21px;background:linear-gradient(112deg,#0C2341 0%,#163F70 68%,#215B99 100%);border:1px solid #244D78;color:#fff;box-shadow:0 10px 28px rgba(18,49,82,.12);}
.dash-hero:after {content:"";position:absolute;right:-6%;top:0;width:50%;height:100%;opacity:.42;background-image:linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px),linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px);background-size:34px 34px;transform:skewX(-8deg);}
.dash-hero .kicker {color:#FFD34D;font-size:.68rem;letter-spacing:.16em;font-weight:800;margin-bottom:12px;}
.dash-hero .hero-title {font-size:clamp(1.65rem,2.7vw,2.35rem);font-weight:850;line-height:1.15;max-width:620px;color:#fff;margin-bottom:12px;}
.dash-hero .hero-copy {color:#C9D9EB;max-width:590px;font-size:.92rem;line-height:1.65;}
.dash-hero .hero-art {position:absolute;right:2%;bottom:0;width:36%;height:88%;z-index:1;opacity:.85;pointer-events:none;}
.dash-hero .hero-art .tower {position:absolute;bottom:0;width:28%;height:67%;background:#0B1D35;border:1px solid #2C5987;box-shadow:inset 0 0 0 8px rgba(255,255,255,.02);}
.dash-hero .hero-art .tower:after {content:"";position:absolute;inset:10px;background:repeating-linear-gradient(0deg,transparent 0 18px,#F4B400 18px 26px,transparent 26px 36px),repeating-linear-gradient(90deg,transparent 0 12px,#F4B400 12px 18px,transparent 18px 25px);opacity:.5;}
.dash-hero .hero-art .tower.t1 {left:12%;height:48%;}.dash-hero .hero-art .tower.t2 {left:42%;height:78%;width:31%;}.dash-hero .hero-art .tower.t3 {right:0;height:55%;width:23%;}
.dash-hero .hero-art .crane {position:absolute;right:10%;top:6%;width:3px;height:80%;background:#F4B400;}.dash-hero .hero-art .crane:before {content:"";position:absolute;top:8%;right:-150px;width:150px;height:3px;background:#F4B400;}.dash-hero .hero-art .crane:after {content:"";position:absolute;top:8%;right:-18px;width:35px;height:25px;border-top:3px solid #F4B400;border-left:3px solid #F4B400;transform:rotate(45deg);}
.dash-feature-grid {display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin:12px 0 22px;}
.dash-feature {background:var(--surface);border:1px solid var(--border);border-radius:16px;padding:17px 18px;min-height:185px;box-shadow:0 3px 14px rgba(14,35,61,.045);}
.dash-feature .feature-icon {width:40px;height:40px;border-radius:11px;display:grid;place-items:center;background:var(--gold-soft);color:var(--navy);font-size:1.1rem;margin-bottom:12px;}
.dash-feature .feature-title {font-size:.98rem;font-weight:800;color:var(--text);margin-bottom:5px;}.dash-feature .feature-copy {font-size:.8rem;line-height:1.55;color:var(--muted);min-height:56px;}.dash-feature .feature-link {display:inline-block;margin-top:9px;color:var(--blue);font-size:.8rem;font-weight:800;border-bottom:2px solid var(--gold);padding-bottom:2px;}
.dash-workflow {display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border:1px solid var(--border);background:var(--surface);border-radius:15px;overflow:hidden;}
.dash-step {padding:15px 17px;border-right:1px solid var(--border);}.dash-step:last-child{border-right:0;}.dash-step .n {width:22px;height:22px;border-radius:50%;display:grid;place-items:center;background:var(--gold);color:#172A43;font-size:.72rem;font-weight:900;margin-bottom:8px;}.dash-step .step-title{font-weight:800;font-size:.84rem;color:var(--text);}.dash-step .step-copy{font-size:.78rem;color:var(--muted);margin-top:4px;}
.mix-results-head {border:1px solid var(--border);border-left:4px solid var(--gold);border-radius:14px;background:var(--surface);padding:15px 18px;margin:12px 0 15px;}.mix-results-kicker{font-size:.65rem;letter-spacing:.14em;font-weight:800;color:var(--blue);}.mix-results-title{font-size:1.22rem;font-weight:850;color:var(--text);margin-top:3px;}.mix-results-desc{font-size:.82rem;color:var(--muted);margin-top:3px;}
@media(max-width:1100px){.dash-feature-grid{grid-template-columns:repeat(2,minmax(0,1fr));}.dash-hero .hero-art{width:30%;opacity:.5;}}
@media(max-width:760px){.block-container,[data-testid="stMainBlockContainer"]{padding-left:.8rem;padding-right:.8rem}.dash-feature-grid{grid-template-columns:1fr}.dash-workflow{grid-template-columns:1fr 1fr}.dash-step:nth-child(2){border-right:0}.dash-step:nth-child(-n+2){border-bottom:1px solid var(--border)}.dash-hero{padding:24px 20px;}.dash-hero .hero-art{display:none;}}
html,body {overflow-y:auto!important;height:auto!important;overscroll-behavior-y:auto;} [data-testid="stApp"],[data-testid="stAppViewContainer"],[data-testid="stMain"],section.main,.main {overflow-y:auto!important;overscroll-behavior-y:auto;} [data-testid="stMainBlockContainer"],.block-container {overflow:visible!important;}
[data-testid="stNumberInput"] input,[data-testid="stTextInput"] input,[data-testid="stSelectbox"] {overscroll-behavior:auto;touch-action:manipulation;}
input[type=number] {-moz-appearance:textfield;appearance:textfield;} input[type=number]::-webkit-outer-spin-button,input[type=number]::-webkit-inner-spin-button {-webkit-appearance:none;margin:0;}
.tbl-wrap {overflow-y:hidden;} [data-testid="stPlotlyChart"],.js-plotly-plot,.plotly {touch-action:pan-y;} iframe {overscroll-behavior:auto;}
@media print {.stApp,body{background:#fff!important;color:#000!important;}[data-testid="stSidebar"],[data-testid="stHeader"],[data-testid="stToolbar"],.stTabs [data-baseweb="tab-list"],.stButton,[data-testid="stDownloadButton"]{display:none!important;}[data-testid="stVerticalBlockBorderWrapper"],[data-testid="stMetric"]{background:#fff!important;border:1px solid #bbb!important;}h1,h2,h3,h4,h5,p,label,span,td,th{color:#000!important;}.kop{background:#fff!important;color:#000!important;border:1px solid #000!important;border-bottom:3px solid #000!important;}.kop .divisi,.kop .alamat{color:#000!important;}.kop-meta td,.kop-meta td.k,.tbl th,.tbl td{background:#fff!important;border-color:#999!important;}}
</style>
"""

JS_SCROLL = """
<script>
(function () { try { var d=window.parent.document; if(d.__mdbScrollFix)return;d.__mdbScrollFix=true;
d.addEventListener('wheel',function(){var a=d.activeElement;if(a&&a.tagName==='INPUT'&&a.type==='number')a.blur();},{passive:true,capture:true}); }catch(e){} })();
</script>
"""


def terapkan_tema() -> None:
    st.session_state.setdefault("mdb_theme", "light")
    pal = _DARK if st.session_state["mdb_theme"] == "dark" else _LIGHT
    css = CSS
    token_map = {"bg":"@@BG@@", "surface":"@@SURFACE@@", "surface2":"@@SURFACE2@@", "border":"@@BORDER@@", "text":"@@TEXT@@", "muted":"@@MUTED@@", "navy":"@@NAVY@@", "navy2":"@@NAVY2@@", "blue":"@@BLUE@@", "gold":"@@GOLD@@", "gold_soft":"@@GOLDSOFT@@", "green":"@@GREEN@@"}
    for k, v in pal.items():
        css = css.replace(token_map[k], v)
    st.markdown(css, unsafe_allow_html=True)
    try:
        import streamlit.components.v1 as components
        components.html(JS_SCROLL, height=0)
    except Exception:
        pass

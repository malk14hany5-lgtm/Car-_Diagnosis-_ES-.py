"""Streamlit web interface (pure Python) for the car diagnosis expert system.
Run:  streamlit run python/app.py
"""
import streamlit as st
from car_diagnosis_expert_system import SYMPTOMS, FAULTS, diagnose

st.set_page_config(page_title="مساعد تشخيص أعطال العربية", page_icon="🚗")

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap');
html, body, .stApp, [class*="css"] {font-family: 'Cairo', sans-serif;}
.stApp {direction: rtl; text-align: right;}
.hero {background: linear-gradient(135deg,#0f172a,#1e3a8a 60%,#1d4ed8); color:#fff;
       padding: 26px 18px; border-radius: 22px; text-align:center; margin-bottom: 18px;}
.hero .logo {width:62px; height:62px; margin:0 auto 8px; border-radius:18px; font-size:30px;
       background: linear-gradient(135deg,#f97316,#ea580c); display:grid; place-items:center;}
.hero h1 {margin:0; font-size:1.5rem; font-weight:800; color:#fff; padding:0;}
.hero p {margin:6px 0 0; opacity:.85; font-size:.92rem;}
div.stButton > button[kind="primary"] {background: linear-gradient(135deg,#f97316,#ea580c);
       border:0; color:#fff; font-weight:800;}
</style>
<div class="hero"><div class="logo">🚗</div>
<h1>مساعد تشخيص أعطال العربية</h1>
<p>نظام خبير بيحلل الأعراض ويحدد العطل المحتمل بنسبة ثقة</p></div>
""",
    unsafe_allow_html=True,
)

GROUPS = [
    ("أصوات", "🔊", ["knocking_noise", "squeal_brake", "grinding_brake", "whine_steering", "clicking_start"]),
    ("لمبات الطبلون", "🚨", ["check_engine", "oil_light", "battery_light", "brake_light"]),
    ("الحرارة والدخان", "🌡️", ["overheating", "coolant_low", "steam_hood", "white_smoke", "blue_smoke", "black_smoke"]),
    ("التشغيل والكهربا", "🔋", ["engine_no_crank", "slow_crank", "dim_lights"]),
    ("الأداء والقيادة", "🛞", ["soft_pedal", "rough_idle", "low_power", "high_fuel", "pulling_side", "vibration_steering"]),
]
LEVELS = {"لا": 0.0, "أحياناً": 0.5, "أيوه": 1.0}


def reset():
    for key in SYMPTOMS:
        st.session_state[key] = "لا"


st.subheader("اختار الأعراض اللي ظاهرة على عربيتك")
counter = st.empty()

facts = {}
tabs = st.tabs([f"{icon} {title}" for title, icon, _ in GROUPS])
for tab, (_, _, keys) in zip(tabs, GROUPS):
    with tab:
        for key in keys:
            choice = st.radio(SYMPTOMS[key], list(LEVELS), horizontal=True, key=key)
            if LEVELS[choice] > 0:
                facts[key] = LEVELS[choice]
counter.caption(f"{len(facts)} أعراض مختارة")

col1, col2 = st.columns([3, 1])
go = col1.button("🔍 شخّص العطل", type="primary", use_container_width=True)
col2.button("إعادة ضبط", on_click=reset, use_container_width=True)

if go:
    if not facts:
        st.info("اختار عرض واحد على الأقل.")
    else:
        results, trace = diagnose(facts)
        if not results:
            st.warning("مفيش تشخيص واضح من الأعراض دي، يفضل فحص في ورشة.")
        for i, (fault, cf) in enumerate(results):
            name_ar, do, avoid, urgent = FAULTS[fault]
            pct = round(min(cf, 1) * 100)
            with st.container(border=True):
                st.markdown(f"### {'🥇 ' if i == 0 else ''}ده ممكن يكون {name_ar}")
                st.progress(pct / 100, text=f"بنسبة {pct} في المية")
                if urgent:
                    st.warning("⚠️ عطل خطير: تجنب السواقة لحد الفحص")
                c1, c2 = st.columns(2)
                c1.error(f"**تجنب:** {avoid}")
                c2.success(f"**اعمل:** {do}")
                with st.expander("ليه رشحنا التشخيص ده؟"):
                    for rule, premise_cf, result_cf in trace:
                        if rule["then"] == fault:
                            st.code(
                                f"{rule['id']}: IF {' + '.join(rule['if'])} THEN {fault}\n"
                                f"rule CF {rule['cf']} | premise CF {premise_cf:.2f} => {result_cf:.2f}",
                                language=None,
                            )

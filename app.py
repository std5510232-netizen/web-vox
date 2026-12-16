import streamlit as st
import json, hashlib, ipaddress
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import tools as tl
import advanced_tools as adv
import pro_labs as pro

st.set_page_config(page_title="AI-Eng Hologram Studio | منتظر علي", page_icon="💠", layout="wide")

# تصميم HUD الهولوغرافي المستوحى من الصورة
st.markdown(
    "<style>"
    "@import url('https://googleapis.com');"
    "html, body, [class*='css'] { font-family: 'Cairo', sans-serif !important; }"
    "#MainMenu, footer {visibility: hidden;} header {background: transparent !important;}"
    ".stApp { background-color: #020611; background-image: linear-gradient(rgba(0, 242, 254, 0.04) 1px, transparent 1px), linear-gradient(90deg, rgba(0, 242, 254, 0.04) 1px, transparent 1px), radial-gradient(circle at 50% 0%, rgba(14, 165, 233, 0.22), transparent 60%); background-size: 40px 40px, 40px 40px, 100% 100%; color: #f8fafc; }"
    ".main, .stTextInput, .stSelectbox, .stMarkdown, .stRadio, .stMetric, .stNumberInput { direction: rtl; text-align: right; }"
    "textarea, code, pre { direction: ltr !important; text-align: left !important; font-family: 'Courier New', monospace !important; background-color: #040b1a !important; border: 1px solid #0284c7 !important; border-radius: 8px !important; color: #00f2fe !important; }"
    ".holo-banner { background: linear-gradient(135deg, rgba(6, 18, 42, 0.88) 0%, rgba(12, 34, 74, 0.85) 100%); backdrop-filter: blur(18px); border: 1px solid rgba(0, 242, 254, 0.45); border-radius: 16px; padding: 22px 28px; margin-bottom: 22px; box-shadow: 0 0 35px rgba(0, 242, 254, 0.18), inset 0 0 20px rgba(168, 85, 247, 0.15); }"
    ".holo-badge { display: inline-block; background: rgba(0, 242, 254, 0.15); color: #00f2fe; border: 1px solid #00f2fe; padding: 2px 12px; border-radius: 20px; font-size: 0.75rem; font-weight: 700; letter-spacing: 1px; }"
    ".holo-title { font-size: 1.95rem; font-weight: 900; background: linear-gradient(90deg, #ffffff, #00f2fe, #a855f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 6px 0; }"
    ".holo-sub { color: #cbd5e1; font-size: 0.96rem; margin: 0; }"
    ".dev-credit { margin-top: 12px; display: inline-block; background: rgba(168, 85, 247, 0.18); border: 1px solid rgba(168, 85, 247, 0.5); color: #e9d5ff; padding: 4px 14px; border-radius: 8px; font-size: 0.88rem; font-weight: 700; }"
    ".stButton > button { background: linear-gradient(90deg, #0284c7, #00c6ff) !important; color: #020611 !important; border: none !important; border-radius: 8px !important; padding: 0.5rem 1.4rem !important; font-weight: 900 !important; box-shadow: 0 0 15px rgba(0, 242, 254, 0.4) !important; }"
    "[data-testid='stSidebar'] { background-color: #030816 !important; border-left: 1px solid rgba(0, 242, 254, 0.25); }"
    ".hud-box { background: rgba(6, 18, 42, 0.75); border: 1px solid rgba(0, 242, 254, 0.35); border-right: 4px solid #00f2fe; border-radius: 10px; padding: 14px; margin-top: 10px; box-shadow: 0 4px 20px rgba(0,0,0,0.5); }"
    ".terminal-header { background: #07132c; color: #00f2fe; padding: 6px 14px; border-radius: 8px 8px 0 0; border: 1px solid #0284c7; border-bottom: none; font-size: 0.82rem; font-weight: bold; direction: ltr; text-align: left; }"
    ".footer-rights { text-align: center; padding: 14px; margin-top: 30px; border-top: 1px solid rgba(0, 242, 254, 0.2); color: #94a3b8; font-size: 0.9rem; }"
    "</style>",
    unsafe_allow_html=True
)

api_key = st.secrets.get("GEMINI_API_KEY", None)

# ترويسة هولوغرافية مع أيقونة HUD مدمجة وحقوق منتظر علي
holo_svg = "<svg width='72' height='72' viewBox='0 0 100 100'><circle cx='50' cy='50' r='44' stroke='#00f2fe' stroke-width='2' fill='none' stroke-dasharray='12 6'/><circle cx='50' cy='50' r='32' stroke='#a855f7' stroke-width='2.5' fill='none' stroke-dasharray='20 8'/><circle cx='50' cy='50' r='14' fill='#00f2fe' opacity='0.85'/></svg>"

st.markdown(
    f"<div class='holo-banner'>"
    f"<div style='display:flex; justify-content:space-between; align-items:center;'>"
    f"<div>"
    f"<span class='holo-badge'>AI-HOLOGRAM CORE v5.0 | PYTHON STUDIO</span>"
    f"<h1 class='holo-title'>منصة الذكاء الاصطناعي والهندسة الرقمية</h1>"
    f"<p class='holo-sub'>بيئة تطوير سحابية متكاملة (44 أداة هندسية): برمجة بايثون، شبكات عصبية، رؤية حاسوبية، ومعالجة بيانات</p>"
    f"<div class='dev-credit'>⚡ تم تطوير هذا الموقع بواسطة منتظر علي</div>"
    f"</div>"
    f"<div>{holo_svg}</div>"
    f"</div></div>",
    unsafe_allow_html=True
)

with st.sidebar:
    st.markdown("### لوحة التحكم الهولوغرافية")
    domain = st.selectbox("اختر الوحدة الهندسية:", [
        "1. بيئة تطوير بايثون (Python IDE)",
        "2. أدوات بايثون الذكية (AI Code Tools)",
        "3. الذكاء الاصطناعي وتعلم الآلة",
        "4. هندسة البيانات وقواعد SQL",
        "5. الرياضيات والإشارات والشبكات",
        "6. الأتمتة والتقارير والاختبارات"
    ])

    if domain == "1. بيئة تطوير بايثون (Python IDE)":
        tool = st.radio("الأداة:", ["محرر بايثون المتوازي (Split IDE)", "مقياس سرعة الأكواد (Benchmark)", "مختبر التعبيرات النمطية (Regex)", "مُحوّل JSON و Python Dict"])
    elif domain == "2. أدوات بايثون الذكية (AI Code Tools)":
        tool = st.radio("الأداة:", ["تتبع الكود خطوة بخطوة (Debugger)", "مُولّد البرمجة الكائنية (OOP)", "فاحص جودة الكود (PEP 8)", "محول الحلقات (List Comprehension)", "توليد التوثيق (Docstrings)", "تحليل التعقيد (Big-O)", "مترجم اللغات (C++ / Python)", "مُولّد اختبارات Pytest الآلية", "مُحوّل الكود لمخطط انسيابي (Flowchart)"])
    elif domain == "3. الذكاء الاصطناعي وتعلم الآلة":
        tool = st.radio("الأداة:", ["محاكي الخلية العصبية (Perceptron)", "مختبر التعلم الآلي (Regression)", "محاكي التصنيف الذكي (KNN Classifier)", "محاكي التجميع الذكي (K-Means Clustering)", "معالجة الصور والرؤية الحاسوبية", "مختبر معالجة اللغات الطبيعية (NLP)", "محاكي الأنظمة الخبيرة (Fuzzy Logic)"])
    elif domain == "4. هندسة البيانات وقواعد SQL":
        tool = st.radio("الأداة:", ["مختبر قواعد البيانات (SQL & SQLite)", "مُولّد البيانات الاصطناعية (Dataset Generator)", "محلل البيانات الإحصائي (Pandas)", "مُحلل السلاسل الزمنية (Time Series)", "مختبر سحب البيانات (Web Scraping)"])
    elif domain == "5. الرياضيات والإشارات والشبكات":
        tool = st.radio("الأداة:", ["مختبر المصفوفات الهندسية (NumPy)", "معالجة الإشارات الرقمية (FFT & Signals)", "حل المسائل الرياضية برمجياً", "مصوّر خوارزميات الترتيب", "حاسبة الشبكات (IP Subnetting)", "مختبر التشفير (Cryptography)", "مختبر ضغط البيانات (RLE Compression)", "مختبر البوابات المنطقية (Logic Gates)", "مُحوّل أنظمة الأعداد (Number Systems)", "راسم الدوال الرياضية"])
    else:
        tool = st.radio("الأداة:", ["مُولّد بوتات تيليجرام (Telegram Bot)", "مُولّد واجهات الويب (UI Builder)", "هندسة الأوامر (Prompt Engineer)", "مُولد تقارير المختبر الجامعية", "نظام الاختبارات التفاعلية", "مستشار المشاريع والمسار المهني"])

    st.divider()
    if not api_key:
        api_key = st.text_input("مفتاح API:", type="password")
    else:
        st.caption("حالة النظام: متصل وجاهز ●")
    st.info("تم تطوير هذا الموقع بواسطة منتظر علي")

# توجيه الأدوات للملفات المختصة
if tool == "محرر بايثون المتوازي (Split IDE)":
    tl.render_split_ide()
elif tool == "مقياس سرعة الأكواد (Benchmark)":
    tl.render_benchmark()
elif tool in ["مختبر المصفوفات الهندسية (NumPy)", "محاكي الخلية العصبية (Perceptron)", "مختبر التعلم الآلي (Regression)", "معالجة الصور والرؤية الحاسوبية", "مختبر التعبيرات النمطية (Regex)", "مُحوّل JSON و Python Dict"]:
    tl.render_math_and_ai_labs(tool, api_key)
elif tool in ["مختبر معالجة اللغات الطبيعية (NLP)", "محاكي التصنيف الذكي (KNN Classifier)", "مُولّد البيانات الاصطناعية (Dataset Generator)", "مختبر قواعد البيانات (SQL & SQLite)", "مختبر البوابات المنطقية (Logic Gates)", "مختبر ضغط البيانات (RLE Compression)"]:
    adv.render_advanced_labs(tool, api_key)
elif tool in ["معالجة الإشارات الرقمية (FFT & Signals)", "محاكي التجميع الذكي (K-Means Clustering)", "مُحوّل أنظمة الأعداد (Number Systems)", "مُحلل السلاسل الزمنية (Time Series)", "محاكي الأنظمة الخبيرة (Fuzzy Logic)", "مُولّد بوتات تيليجرام (Telegram Bot)", "مُحوّل الكود لمخطط انسيابي (Flowchart)", "مُولّد اختبارات Pytest الآلية", "هندسة الأوامر (Prompt Engineer)", "مُولّد واجهات الويب (UI Builder)", "مختبر سحب البيانات (Web Scraping)", "مستشار المشاريع والمسار المهني"]:
    pro.render_pro_labs(tool, api_key)
elif tool in ["تتبع الكود خطوة بخطوة (Debugger)", "مُولّد البرمجة الكائنية (OOP)", "فاحص جودة الكود (PEP 8)", "محول الحلقات (List Comprehension)", "توليد التوثيق (Docstrings)", "تحليل التعقيد (Big-O)", "مترجم اللغات (C++ / Python)", "حل المسائل الرياضية برمجياً", "مُولد تقارير المختبر الجامعية"]:
    st.subheader(tool)
    u_in = st.text_area("أدخل الكود أو المطلوب هنا:", height=170)
    if st.button("تنفيذ التحليل") and u_in.strip():
        with st.spinner("جاري المعالجة..."):
            res = tl.ask_ai(f"نفذ مهمة ({tool}) للمدخل التالي باللغة العربية مع أمثلة بايثون:\n{u_in}", api_key)
            if res: st.markdown(res)
elif tool == "محلل البيانات الإحصائي (Pandas)":
    st.subheader("التحليل الإحصائي لمجموعات البيانات")
    csv_f = st.file_uploader("ارفع ملف CSV:", type=["csv"])
    df = pd.read_csv(csv_f) if csv_f else pd.DataFrame({"المادة": ["البرمجة", "الرياضيات", "الذكاء الاصطناعي"], "المتوسط": [85, 79, 91]})
    st.dataframe(df, use_container_width=True); st.dataframe(df.describe(), use_container_width=True)
elif tool == "مصوّر خوارزميات الترتيب":
    st.subheader("المحاكاة البصرية لخوارزمية Bubble Sort")
    nums = st.text_input("الأرقام:", value="64, 34, 25, 12, 22, 11, 90")
    if st.button("توليد الخطوات"):
        arr = [int(x.strip()) for x in nums.split(",") if x.strip()]
        steps = [arr.copy()]
        for i in range(len(arr)):
            for j in range(0, len(arr)-i-1):
                if arr[j] > arr[j+1]: arr[j], arr[j+1] = arr[j+1], arr[j]; steps.append(arr.copy())
        st.session_state["steps"] = steps
    if "steps" in st.session_state:
  

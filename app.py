import streamlit as st
import sys, io, re, time, json, hashlib, ipaddress
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image, ImageOps, ImageFilter
from google import genai

st.set_page_config(page_title="AI-Eng Studio Pro", page_icon="💠", layout="wide")

st.markdown(
    "<style>"
    "@import url('https://googleapis.com');"
    "html, body, [class*='css'] { font-family: 'Cairo', sans-serif !important; }"
    "#MainMenu, footer {visibility: hidden;} header {background: transparent !important;}"
    ".stApp { background-color: #030712; background-image: radial-gradient(at 0% 0%, rgba(29, 78, 216, 0.22) 0px, transparent 50%), radial-gradient(at 100% 100%, rgba(14, 165, 233, 0.18) 0px, transparent 50%); color: #f8fafc; }"
    ".main, .stTextInput, .stSelectbox, .stMarkdown, .stRadio, .stMetric, .stNumberInput { direction: rtl; text-align: right; }"
    "textarea, code, pre { direction: ltr !important; text-align: left !important; font-family: 'Courier New', monospace !important; background-color: #090d16 !important; border: 1px solid #1e293b !important; border-radius: 8px !important; color: #38bdf8 !important; }"
    ".studio-header { background: rgba(15, 23, 42, 0.75); backdrop-filter: blur(16px); border: 1px solid rgba(56, 189, 248, 0.3); border-right: 5px solid #0284c7; padding: 20px 26px; border-radius: 14px; margin-bottom: 20px; }"
    ".studio-title { font-size: 1.8rem; font-weight: 900; color: #ffffff; margin: 0; }"
    ".studio-subtitle { font-size: 0.95rem; color: #94a3b8; margin-top: 4px; }"
    ".badge-pro { display: inline-block; background: rgba(2, 132, 199, 0.25); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.45); padding: 2px 12px; border-radius: 20px; font-size: 0.75rem; font-weight: 700; margin-bottom: 6px; }"
    ".stButton > button { background: #0284c7 !important; color: #ffffff !important; border: none !important; border-radius: 8px !important; padding: 0.5rem 1.3rem !important; font-weight: 700 !important; }"
    "[data-testid='stSidebar'] { background-color: #060b19 !important; border-left: 1px solid #1e293b; }"
    ".glass-box { background: rgba(15, 23, 42, 0.65); border: 1px solid #1e293b; border-right: 4px solid #38bdf8; border-radius: 10px; padding: 14px; margin-top: 10px; }"
    ".terminal-header { background: #0f172a; color: #94a3b8; padding: 6px 14px; border-radius: 8px 8px 0 0; border: 1px solid #1e293b; border-bottom: none; font-size: 0.82rem; font-weight: bold; direction: ltr; text-align: left; }"
    "</style>",
    unsafe_allow_html=True
)

api_key = st.secrets.get("GEMINI_API_KEY", None)

st.markdown(
    "<div class='studio-header'>"
    "<span class='badge-pro'>PYTHON & AI ENGINEERING STUDIO v4.0</span>"
    "<h1 class='studio-title'>منصة هندسة البرمجيات والذكاء الاصطناعي</h1>"
    "<p class='studio-subtitle'>بيئة تطوير متوازية (Split-IDE) وأدوات هندسية متقدمة لبايثون، الخوارزميات، والشبكات العصبية</p>"
    "</div>",
    unsafe_allow_html=True
)

with st.sidebar:
    st.markdown("### وحدات النظام الهندسي")
    domain = st.selectbox("اختر التخصص:", [
        "1. بيئة تطوير بايثون (Python IDE)",
        "2. أدوات بايثون المتقدمة (Pro Tools)",
        "3. هندسة البيانات والنصوص (Data & Regex)",
        "4. الذكاء الاصطناعي والشبكات العصبية",
        "5. الرياضيات والخوارزميات والشبكات",
        "6. المختبر الأكاديمي والتقارير"
    ])

    if domain == "1. بيئة تطوير بايثون (Python IDE)":
        tool = st.radio("اختر الأداة:", ["محرر ومفسر بايثون المتوازي (Split IDE)", "مقياس سرعة الأكواد (Benchmark Timer)", "مُتتبع تنفيذ الكود خطوة بخطوة (Debugger)", "مترجم اللغات (C++ / Python)"])
    elif domain == "2. أدوات بايثون المتقدمة (Pro Tools)":
        tool = st.radio("اختر الأداة:", ["مُولّد البرمجة الكائنية (OOP Generator)", "فاحص جودة الكود (PEP 8 Linter)", "محول الحلقات إلى List Comprehension", "مُولّد التوثيق البرمجي (Docstrings)", "تحليل التعقيد الزمني (Big-O Profiler)"])
    elif domain == "3. هندسة البيانات والنصوص (Data & Regex)":
        tool = st.radio("اختر الأداة:", ["مختبر التعبيرات النمطية (Regex Lab)", "مُحوّل JSON و Python Dict", "مختبر معالجة الأخطاء (Try-Except Lab)", "محلل البيانات الإحصائي (Pandas)"])
    elif domain == "4. الذكاء الاصطناعي والشبكات العصبية":
        tool = st.radio("اختر الأداة:", ["محاكي الخلية العصبية (Perceptron Lab)", "مختبر التعلم الآلي (Linear Regression)", "معالجة الصور والرؤية الحاسوبية"])
    elif domain == "5. الرياضيات والخوارزميات والشبكات":
        tool = st.radio("اختر الأداة:", ["مختبر المصفوفات الهندسية (NumPy Lab)", "حل المسائل الرياضية برمجياً", "مصوّر خوارزميات الترتيب", "حاسبة الشبكات الفرعية (IP Subnetting)", "مختبر التشفير (Cryptography)", "راسم الدوال الرياضية"])
    else:
        tool = st.radio("اختر الأداة:", ["مُولد تقارير المختبر الجامعية", "نظام الاختبارات التفاعلية", "مرجع الأكواد الهندسية"])

    st.divider()
    if not api_key:
        api_key = st.text_input("مفتاح الربط البرمجي (API Key):", type="password")
    else:
        st.caption("حالة الخادم: متصل وجاهز ●")

def run_ai_engine(prompt):
    if not api_key:
        st.warning("يرجى تفعيل مفتاح الربط البرمجي من الإعدادات أولاً.")
        return None
    try:
        client = genai.Client(api_key=api_key)
        return client.models.generate_content(model="gemini-2.5-flash", contents=prompt).text
    except Exception as e:
        st.error(f"خطأ في الاتصال بالخادم: {e}")
        return None

if tool == "محرر ومفسر بايثون المتوازي (Split IDE)":
    st.subheader("بيئة التطوير المتوازية (Code Editor & Live Terminal)")
    default_code = "import math\n\ndef analyze(nums):\n    avg = sum(nums) / len(nums)\n    std = math.sqrt(sum((x - avg)**2 for x in nums) / len(nums))\n    return avg, std\n\ndata = [85, 90, 78, 92, 88]\nm, s = analyze(data)\nprint(f'Mean: {m:.2f} | Std Dev: {s:.2f}')"
    col_code, col_out = st.columns([1.15, 0.85])
    with col_code:
        st.markdown("<div class='terminal-header'>📄 main.py (Code Editor)</div>", unsafe_allow_html=True)
        user_code = st.text_area("محرر الكود:", value=default_code, height=260, label_visibility="collapsed")
        run_clicked = st.button("▶ تشغيل الكود (Run Code)", use_container_width=True)
    with col_out:
        st.markdown("<div class='terminal-header'>💻 Terminal Output (النتيجة المباشرة)</div>", unsafe_allow_html=True)
        old_stdout = sys.stdout
        redirected_output = sys.stdout = io.StringIO()
        try:
            exec(user_code, {})
            sys.stdout = old_stdout
            out_txt = redirected_output.getvalue() or "# تم التنفيذ بنجاح (لا توجد مخرجات للطباعة)."
            st.code(out_txt, language="text")
            if run_clicked:
                st.success("تم التحديث والتنفيذ بنجاح.")
        except Exception as e:
            sys.stdout = old_stdout
            st.error(f"Traceback Error:\n{e}")

elif tool == "مقياس سرعة الأكواد (Benchmark Timer)":
    st.subheader("مقارنة سرعة تنفيذ الخوارزميات (Execution Benchmark)")
    c1, c2 = st.columns(2)
    with c1:
        code_a = st.text_area("الطريقة الأولى (Code A):", value="res = []\nfor i in range(10000):\n    res.append(i**2)", height=150)
    with c2:
        code_b = st.text_area("الطريقة الثانية (Code B):", value="res = [i**2 for i in range(10000)]", height=150)
    if st.button("قياس ومقارنة السرعة"):
        try:
            t0 = time.perf_counter()
            for _ in range(50):
                exec(code_a, {})
            time_a = (time.perf_counter() - t0) * 1000
            t1 = time.perf_counter()
            for _ in range(50):
                exec(code_b, {})
            time_b = (time.perf_counter() - t1) * 1000
            st.markdown(f"<div class='glass-box'><p><b>زمن Code A:</b> {time_a:.3f} ms</p><p><b>زمن Code B:</b> {time_b:.3f} ms</p></div>", unsafe_allow_html=True)
            if time_b < time_a:
                st.success(f"الطريقة الثانية أسرع بمقدار {time_a / max(time_b, 0.0001):.2f} مرة!")
            else:
                st.info(f"الطريقة الأولى أسرع بمقدار {time_b / max(time_a, 0.0001):.2f} مرة!")
        except Exception as e:
            st.error(f"خطأ في أحد الأكواد: {e}")

elif tool == "مُتتبع تنفيذ الكود خطوة بخطوة (Debugger)":
    st.subheader("تتبع قيم المتغيرات وحالة الذاكرة (Step-by-Step Trace)")
    dbg_code = st.text_area("أدخل كود بايثون:", value="total = 0\nfor i in range(1, 5):\n    total += i * 2\nprint(total)", height=160)
    if st.button("تتبع التنفيذ خطوة بخطوة") and dbg_code.strip():
        with st.spinner("جاري التتبع..."):
            res = run_ai_engine(f"قم بعمل جدول تتبع (Trace Table) للكود التالي سطراً بسطر بالعربية:\n{dbg_code}")
            if res:
                st.markdown(res)

elif tool == "مترجم اللغات (C++ / Python)":
    st.subheader("التحويل الهندسي بين C++ و Python")
    direction = st.radio("مسار التحويل:", ["من C++ إلى Python", "من Python إلى C++"], horizontal=True)
    src_code = st.text_area("الكود المصدري:", height=180)
    if st.button("ترجمة الكود") and src_code.strip():
        with st.spinner("جاري التحويل..."):
            res = run_ai_engine(f"حول هذا الكود {direction} ولخص الفروقات الجوهرية بالعربية:\n{src_code}")
            if res:
                st.markdown(res)

elif tool == "مُولّد البرمجة الكائنية (OOP Generator)":
    st.subheader("بناء هياكل البرمجة الكائنية (OOP)")
    c1, c2 = st.columns(2)
    with c1:
        class_name = st.text_input("اسم الفئة (Class):", value="RobotArm")
    with c2:
        attributes = st.text_input("الخصائص (Attributes):", value="model, dof, battery")
    methods = st.text_input("الدوال (Methods):", value="move, check_battery")
    if st.button("توليد كود OOP"):
        with st.spinner("جاري البناء..."):
            res = run_ai_engine(f"اكتب كود بايثون احترافي لـ Class باسم {class_name} بخصائص ({attributes}) ودوال ({methods}) مع شرح بالعربية.")
            if res:
                st.markdown(res)

elif tool == "فاحص جودة الكود (PEP 8 Linter)":
  

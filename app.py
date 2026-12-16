import streamlit as st
import sys
import io
import re
import time
import json
import hashlib
import ipaddress
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image, ImageOps, ImageFilter
from google import genai

# ==========================================
# إعدادات الصفحة الأساسية
# ==========================================
st.set_page_config(
    page_title="AI-Eng Studio Pro | بيئة بايثون والذكاء الاصطناعي",
    page_icon="💠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# تصميم UI احترافي (Glassmorphism + خط Cairo)
# ==========================================
css_style = """
<style>
@import url('https://googleapis.com');

html, body, [class*="css"] {
    font-family: 'Cairo', sans-serif !important;
}

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {background: transparent !important;}

.stApp {
    background-color: #030712;
    background-image: 
        radial-gradient(at 0% 0%, rgba(29, 78, 216, 0.2) 0px, transparent 50%),
        radial-gradient(at 100% 100%, rgba(14, 165, 233, 0.16) 0px, transparent 50%);
    color: #f8fafc;
}

.main, .stTextInput, .stSelectbox, .stMarkdown, .stRadio, .stMetric, .stNumberInput {
    direction: rtl;
    text-align: right;
}

textarea, code, pre {
    direction: ltr !important;
    text-align: left !important;
    font-family: 'Courier New', monospace !important;
    background-color: #090d16 !important;
    border: 1px solid #1e293b !important;
    border-radius: 8px !important;
    color: #38bdf8 !important;
}

.studio-header {
    background: rgba(15, 23, 42, 0.7);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(56, 189, 248, 0.3);
    border-right: 5px solid #0284c7;
    padding: 22px 28px;
    border-radius: 14px;
    margin-bottom: 22px;
    box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.7);
}
.studio-title {
    font-size: 1.85rem;
    font-weight: 900;
    color: #ffffff;
    margin: 0;
}
.studio-subtitle {
    font-size: 0.95rem;
    color: #94a3b8;
    margin-top: 5px;
}
.badge-pro {
    display: inline-block;
    background: rgba(2, 132, 199, 0.25);
    color: #38bdf8;
    border: 1px solid rgba(56, 189, 248, 0.45);
    padding: 2px 12px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 700;
    margin-bottom: 6px;
}

.stButton > button {
    background: #0284c7 !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.55rem 1.4rem !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    box-shadow: 0 4px 12px rgba(2, 132, 199, 0.35) !important;
}
.stButton > button:hover {
    background: #0369a1 !important;
}

[data-testid="stSidebar"] {
    background-color: #060b19 !important;
    border-left: 1px solid #1e293b;
}

.glass-box {
    background: rgba(15, 23, 42, 0.65);
    border: 1px solid #1e293b;
    border-right: 4px solid #38bdf8;
    border-radius: 10px;
    padding: 16px;
    margin-top: 10px;
}
.terminal-header {
    background: #0f172a;
    color: #94a3b8;
    padding: 6px 14px;
    border-radius: 8px 8px 0 0;
    border: 1px solid #1e293b;
    border-bottom: none;
    font-size: 0.82rem;
    font-weight: bold;
    direction: ltr;
    text-align: left;
}
</style>
"""
st.markdown(css_style, unsafe_allow_html=True)

# جلب مفتاح API من Secrets
api_key = st.secrets.get("GEMINI_API_KEY", None)

# الترويسة الرئيسية
header_html = """
<div class="studio-header">
    <span class="badge-pro">PYTHON & AI ENGINEERING STUDIO v4.0</span>
    <h1 class="studio-title">منصة هندسة البرمجيات والذكاء الاصطناعي</h1>
    <p class="studio-subtitle">بيئة تطوير متوازية (Split-IDE) وأدوات هندسية متقدمة لبايثون، الخوارزميات، والشبكات العصبية</p>
</div>
"""
st.markdown(header_html, unsafe_allow_html=True)

# القائمة الجانبية المنظمة
with st.sidebar:
    st.markdown("### وحدات النظام الهندسي")
    domain = st.selectbox(
        "اختر التخصص:",
        [
            "1. بيئة تطوير بايثون (Python IDE)",
            "2. أدوات بايثون المتقدمة (Pro Tools)",
            "3. هندسة البيانات والنصوص (Data & Regex)",
            "4. الذكاء الاصطناعي والشبكات العصبية",
            "5. الرياضيات والخوارزميات والشبكات",
            "6. المختبر الأكاديمي والتقارير"
        ]
    )

    if domain == "1. بيئة تطوير بايثون (Python IDE)":
        tool = st.radio("اختر الأداة:", [
            "محرر ومفسر بايثون المتوازي (Split IDE)",
            "مقياس سرعة الأكواد (Benchmark Timer)",
            "مُتتبع تنفيذ الكود خطوة بخطوة (Debugger)",
            "مترجم اللغات (C++ / Python)"
        ])
    elif domain == "2. أدوات بايثون المتقدمة (Pro Tools)":
        tool = st.radio("اختر الأداة:", [
            "مُولّد البرمجة الكائنية (OOP Generator)",
            "فاحص جودة الكود (PEP 8 Linter)",
            "محول الحلقات إلى List Comprehension",
            "مُولّد التوثيق البرمجي (Docstrings)",
            "تحليل التعقيد الزمني (Big-O Profiler)"
        ])
    elif domain == "3. هندسة البيانات والنصوص (Data & Regex)":
        tool = st.radio("اختر الأداة:", [
            "مختبر التعبيرات النمطية (Regex Lab)",
            "مُحوّل JSON و Python Dict",
            "مختبر معالجة الأخطاء (Try-Except Lab)",
            "محلل البيانات الإحصائي (Pandas)"
        ])
    elif domain == "4. الذكاء الاصطناعي والشبكات العصبية":
        tool = st.radio("اختر الأداة:", [
            "محاكي الخلية العصبية (Perceptron Lab)",
            "مختبر التعلم الآلي (Linear Regression)",
            "معالجة الصور والرؤية الحاسوبية"
        ])
    elif domain == "5. الرياضيات والخوارزميات والشبكات":
        tool = st.radio("اختر الأداة:", [
            "مختبر المصفوفات الهندسية (NumPy Lab)",
            "حل المسائل الرياضية برمجياً",
            "مصوّر خوارزميات الترتيب",
            "حاسبة الشبكات الفرعية (IP Subnetting)",
            "مختبر التشفير (Cryptography)",
            "راسم الدوال الرياضية"
        ])
    else:
        tool = st.radio("اختر الأداة:", [
            "مُولد تقارير المختبر الجامعية",
            "نظام الاختبارات التفاعلية",
            "مرجع الأكواد الهندسية"
        ])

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
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        st.error(f"خطأ في الاتصال بالخادم: {e}")
        return None

# ==========================================
# 1. محرر ومفسر بايثون المتوازي (Split IDE)
# ==========================================
if tool == "محرر ومفسر بايثون المتوازي (Split IDE)":
    st.subheader("بيئة التطوير المتوازية (Code Editor & Live Terminal)")
    default_code = (
        "import math\n\n"
        "def analyze_numbers(nums):\n"
        "    avg = sum(nums) / len(nums)\n"
        "    variance = sum((x - avg) ** 2 for x in nums) / len(nums)\n"
        "    return avg, math.sqrt(variance)\n\n"
        "data = [85, 90, 78, 92, 88]\n"
        "mean, std_dev = analyze_numbers(data)\n"
        "print(f'Data: {data}')\n"
        "print(f'Mean: {mean:.2f}')\n"
        "print(f'Standard Deviation: {std_dev:.2f}')"
    )
    
    col_code, col_out = st.columns([1.15, 0.85])
    
    with col_code:
        st.markdown('<div class="terminal-header">📄 main.py (Code Editor)</div>', unsafe_allow_html=True)
        user_code = st.text_area("محرر الكود:", value=default_code, height=280, label_visibility="collapsed")
        run_clicked = st.button("▶ تشغيل الكود (Run Code)", use_container_width=True)
        
    with col_out:
        st.markdown('<div class="terminal-header">💻 Terminal Output (النتيجة المباشرة)</div>', unsafe_allow_html=True)
        old_stdout = sys.stdout
        redirected_output = sys.stdout = io.StringIO()
        try:
            exec(user_code, {})
            sys.stdout = old_stdout
            output_text = redirected_output.getvalue()
            if not output_text.strip():
                output_text = "# تم تنفيذ الكود بنجاح (لا توجد مخرجات للطباعة)."
            st.code(output_text, language="text")
            if run_clicked:
                st.success("تم التحديث والتنفيذ بنجاح.")
        except Exception as e:
            sys.stdout = old_stdout
            st.error(f"Traceback Error:\n{e}")

# ==========================================
# 2. مقياس سرعة الأكواد (Benchmark Timer)
# ==========================================
elif tool == "مقياس سرعة الأكواد (Benchmark Timer)":
    st.subheader("مقارنة سرعة تنفيذ الخوارزميات (Execution Benchmark)")
    st.write("قارن بين طريقتين لحل نفس المشكلة البرمجية واحسب الزمن الفعلي بالمللي ثانية.")
    c1, c2 = st.columns(2)
    with c1:
        code_a = st.text_area("الطريقة الأولى (Code A - مثلاً حلقة تقليدية):", value="res = []\nfor i in range(10000):\n    res.append(i**2)", height=150)
    with c2:
        code_b = st.text_area("الطريقة الثانية (Code B - مثلاً List Comprehension):", value="res = [i**2 for i in range(10000)]", height=150)
        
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

            st.markdown(f"""
            <div class="glass-box">
                <p><b>زمن تنفيذ الطريقة الأولى (Code A):</b> {time_a:.3f} ms</p>
                <p><b>زمن تنفيذ الطريقة الثانية (Code B):</b> {time_b:.3f} ms</p>
            </div>
          

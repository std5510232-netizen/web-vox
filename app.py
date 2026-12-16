import streamlit as st
import sys
import io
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
    page_title="AI-Eng Studio | بيئة هندسة الذكاء الاصطناعي",
    page_icon="💠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# تصميم UI احترافي (Glassmorphism + خط Cairo)
# ==========================================
st.markdown("""
    <style>
    @import url('https://googleapis.com');

    /* تطبيق الخط العربي الاحترافي على كامل المنصة */
    html, body, [class*="css"] {
        font-family: 'Cairo', sans-serif !important;
    }

    /* إخفاء العلامات الافتراضية للمنصة */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {background: transparent !important;}

    /* الخلفية الهندسية العميقة */
    .stApp {
        background-color: #030712;
        background-image: 
            radial-gradient(at 0% 0%, rgba(29, 78, 216, 0.18) 0px, transparent 50%),
            radial-gradient(at 100% 100%, rgba(14, 165, 233, 0.15) 0px, transparent 50%);
        color: #f8fafc;
    }

    .main, .stTextInput, .stSelectbox, .stMarkdown, .stRadio, .stMetric, .stNumberInput {
        direction: rtl;
        text-align: right;
    }

    /* تنسيق محرر الأكواد بخط برمجي احترافي */
    textarea, code, pre {
        direction: ltr !important;
        text-align: left !important;
        font-family: 'JetBrains Mono', monospace !important;
        background-color: #090d16 !important;
        border: 1px solid #1e293b !important;
        border-radius: 8px !important;
        color: #38bdf8 !important;
    }

    /* ترويسة المنصة الزجاجية */
    .studio-header {
        background: rgba(15, 23, 42, 0.65);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(56, 189, 248, 0.25);
        border-right: 5px solid #0284c7;
        padding: 24px 30px;
        border-radius: 14px;
        margin-bottom: 24px;
        box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.7);
    }
    .studio-title {
        font-size: 1.9rem;
        font-weight: 900;
        color: #ffffff;
        margin: 0;
        letter-spacing: -0.5px;
    }
    .studio-subtitle {
        font-size: 0.98rem;
        color: #94a3b8;
        margin-top: 6px;
        font-weight: 400;
    }
    .badge-pro {
        display: inline-block;
        background: rgba(2, 132, 199, 0.2);
        color: #38bdf8;
        border: 1px solid rgba(56, 189, 248, 0.4);
        padding: 2px 10px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
        margin-bottom: 8px;
    }

    /* الأزرار الاحترافية */
    .stButton > button {
        background: #0284c7 !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.55rem 1.4rem !important;
        font-weight: 700 !important;
        font-size: 0.95rem !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 4px 12px rgba(2, 132, 199, 0.3) !important;
    }
    .stButton > button:hover {
        background: #0369a1 !important;
        transform: translateY(-1px);
    }

    /* القائمة الجانبية */
    [data-testid="stSidebar"] {
        background-color: #060b19 !important;
        border-left: 1px solid #1e293b;
    }

    /* البطاقات الداخلية */
    .glass-box {
        background: rgba(15, 23, 42, 0.5);
        border: 1px solid #1e293b;
        border-radius: 12px;
        padding: 18px;
        margin-bottom: 16px;
    }
    </style>
""", unsafe_allow_html=True)

# جلب مفتاح API من Secrets
api_key = st.secrets.get("GEMINI_API_KEY", None)

# الترويسة الرئيسية النظيفة
st.markdown("""
    <div class="studio-header">
        <span class="badge-pro">AI ENGINEERING WORKSPACE v3.0</span>
        <h1 class="studio-title">مختبر هندسة الذكاء الاصطناعي والحوسبة</h1>
        <p class="studio-subtitle">بيئة تطوير ومحاكاة متكاملة للخوارزميات، الشبكات العصبية، الرؤية الحاسوبية، والبرمجة بلغة بايثون</p>
    </div>
""", unsafe_allow_html=True)

# القائمة الجانبية المهيكلة
with st.sidebar:
    st.markdown("### وحدات النظام")
    domain = st.selectbox(
        "اختر التخصص الفرعي:",
        [
            "البرمجة وهندسة البرمجيات",
            "الذكاء الاصطناعي والشبكات العصبية",
            "الرياضيات والخوارزميات والشبكات",
            "المختبر الأكاديمي والتقارير"
        ]
    )

    if domain == "البرمجة وهندسة البرمجيات":
        tool = st.radio("الأدوات المتاحة:", [
            "مفسر بايثون السحابي (Compiler)",
            "تحليل الأداء والتعقيد (Big-O Profiler)",
            "مترجم اللغات (C++ / Python)",
            "مُولد تقارير المختبر الجامعية"
        ])
    elif domain == "الذكاء الاصطناعي والشبكات العصبية":
        tool = st.radio("الأدوات المتاحة:", [
            "محاكي الخلية العصبية (Perceptron Lab)",
            "مختبر التعلم الآلي (Linear Regression)",
            "معالجة الصور والرؤية الحاسوبية"
        ])
    elif domain == "الرياضيات والخوارزميات والشبكات":
        tool = st.radio("الأدوات المتاحة:", [
            "حل المسائل الرياضية برمجياً",
            "مصوّر خوارزميات الترتيب",
            "حاسبة الشبكات الفرعية (IP Subnetting)",
            "مختبر التشفير (Cryptography)",
            "راسم الدوال الرياضية"
        ])
    else:
        tool = st.radio("الأدوات المتاحة:", [
            "محلل البيانات الإحصائي (Pandas)",
            "نظام الاختبارات التفاعلية",
            "مرجع الأكواد الهندسية"
        ])

    st.divider()
    if not api_key:
        api_key = st.text_input("مفتاح الربط البرمجي (API Key):", type="password")
    else:
        st.caption("حالة النظام: متصل بالخادم السحابي ●")

# دالة الاتصال بالنموذج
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
# 1. مفسر بايثون السحابي
# ==========================================
if tool == "مفسر بايثون السحابي (Compiler)":
    st.subheader("مفسر أكواد بايثون المباشر")
    default_code = """import numpy as np

# مثال: حساب القيم الذاتية لمصفوفة هندسية
matrix = np.array([,])
eigenvalues, _ = np.linalg.eig(matrix)

print("المصفوفة المدخلة:\n", matrix)
print("القيم الذاتية (Eigenvalues):", eigenvalues)"""
    user_code = st.text_area("محرر الكود:", value=default_code, height=240)
    if st.button("تنفيذ الكود (Execute)"):
        old_stdout = sys.stdout
        redirected_output = sys.stdout = io.StringIO()
        try:
            exec(user_code, {})
            sys.stdout = old_stdout
            st.success("المخرجات التنفيذية:")
            st.code(redirected_output.getvalue(), language="text")
        except Exception as e:
            sys.stdout = old_stdout
            st.error(f"خطأ أثناء التنفيذ:\n{e}")

# ==========================================
# 2. تحليل الأداء والتعقيد Big-O
# ==========================================
elif tool == "تحليل الأداء والتعقيد (Big-O Profiler)":
    st.subheader("تحليل جودة الكود والتعقيد الزمني")
    mode = st.selectbox("نوع الفحص:", [
        "اكتشاف الأخطاء البرمجية وإصلاحها",
        "تحليل التعقيد الزمني والمكاني (Time & Space Complexity)",
        "إعادة هيكلة الكود لرفع الكفاءة (Code Refactoring)"
    ])
    code_in = st.text_area("أدخل الكود البرمجي:", height=190)
    if st.button("بدء الفحص الهندسي"):
        if code_in.strip():
            with st.spinner("جاري تحليل البنية البرمجية..."):
                res = run_ai_engine(f"بصفتك مهندس برمجيات أول، قم بـ ({mode}) للكود التالي باللغة العربية الأكاديمية الدقيقة:\n{code_in}")
                if res:
                    st.markdown(res)

# ==========================================
# 3. مترجم اللغات C++ / Python
# ==========================================
elif tool == "مترجم اللغات (C++ / Python)":
    st.subheader("التحويل الهندسي بين C++ و Python")
    direction = st.radio("مسار التحويل:", ["من C++ إلى Python", "من Python إلى C++"], horizontal=True)
    src_code = st.text_area("الكود المصدري:", height=190)
    if st.button("ترجمة الكود"):
        if src_code.strip():
            with st.spinner("جاري التحويل..."):
                res = run_ai_engine(f"حول هذا الكود {direction} مع الحفاظ على نفس المنطق الرياضي، ثم لخص الفروقات الجوهرية في إدارة الذاكرة والصياغة بالعربية:\n{src_code}")
                if res:
                    st.markdown(res)

# ==========================================
# 4. مولد تقارير المختبر الجامعية (ميزة جديدة)
# ==========================================
elif tool == "مُولد تقارير المختبر الجامعية":
    st.subheader("إعداد تقارير المختبرات البرمجية (Lab Report Generator)")
    st.write("أدخل الكود الذي نفذته في المختبر ليقوم النظام بصياغة تقرير أكاديمي متكامل جاهز للطباعة والتسليم.")
    exp_title = st.text_input("عنوان التجربة المختبرية:", value="تطبيق خوارزميات البحث في بايثون")
    lab_code = st.text_area("كود التجربة:", height=170)
    if st.button("توليد التقرير الأكاديمي"):
        if lab_code.strip():
            with st.spinner("جاري صياغة التقرير..."):
                prompt = f"""اكتب تقريراً جامعياً هندسياً باللغة العربية لتجربة مختبر بعنوان "{exp_title}".
                يجب أن يتضمن التقرير الأقسام التالية بأسلوب أكاديمي رصين:
                1. الهدف من التجربة (Objective)
                2. الأدوات والمكتبات المستخدمة (Tools & Libraries)
  

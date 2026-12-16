import streamlit as st
import sys
import io
import json
import hashlib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image, ImageOps, ImageFilter
from google import genai

# ==========================================
# إعدادات الصفحة الرئيسية وتصميم VIP الأزرق
# ==========================================
st.set_page_config(
    page_title="منصة النخبة لهندسة الذكاء الاصطناعي",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# تصميم CSS احترافي باللون الأزرق الملكي وبطاقات VIP
st.markdown("""
    <style>
    /* الخلفية العامة والنصوص */
    .stApp {
        background: linear-gradient(135deg, #060d1f 0%, #0b1938 50%, #081229 100%);
        color: #e2e8f0;
    }
    .main, .stTextInput, .stSelectbox, .stMarkdown, .stRadio, .stMetric {
        direction: rtl;
        text-align: right;
    }
    /* إبقاء الأكواد من اليسار لليمين */
    textarea, code, pre {
        direction: ltr !important;
        text-align: left !important;
        font-family: 'Courier New', monospace !important;
        background-color: #0d1b3e !important;
        border: 1px solid #1e40af !important;
        border-radius: 10px !important;
    }
    /* تصميم البطاقة الرئيسية VIP */
    .vip-banner {
        background: linear-gradient(90deg, #1e3a8a 0%, #2563eb 50%, #0284c7 100%);
        padding: 25px;
        border-radius: 16px;
        border: 1px solid #60a5fa;
        box-shadow: 0 8px 32px rgba(37, 99, 235, 0.35);
        margin-bottom: 25px;
        text-align: center;
    }
    .vip-banner h1 {
        color: #ffffff !important;
        font-size: 2.1rem;
        margin-bottom: 8px;
        text-shadow: 0 2px 4px rgba(0,0,0,0.3);
    }
    .vip-banner p {
        color: #dbeafe !important;
        font-size: 1.05rem;
        margin: 0;
    }
    /* تصميم الأزرار الزرقاء المتوهجة */
    .stButton > button {
        background: linear-gradient(90deg, #2563eb 0%, #0284c7 100%) !important;
        color: white !important;
        border: 1px solid #38bdf8 !important;
        border-radius: 10px !important;
        padding: 0.5rem 1.5rem !important;
        font-weight: bold !important;
        box-shadow: 0 4px 14px rgba(2, 132, 199, 0.4) !important;
        transition: all 0.3s ease !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(56, 189, 248, 0.6) !important;
    }
    /* القائمة الجانبية */
    [data-testid="stSidebar"] {
        background-color: #071024 !important;
        border-left: 1px solid #1e3a8a;
    }
    /* بطاقات الإحصائيات */
    .vip-card {
        background: rgba(15, 23, 42, 0.8);
        border: 1px solid #1d4ed8;
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 15px;
    }
    </style>
""", unsafe_allow_html=True)

# جلب مفتاح API تلقائياً من Secrets
api_key = st.secrets.get("GEMINI_API_KEY", None)

# ترويسة VIP
st.markdown("""
    <div class="vip-banner">
        <h1>💎 منصة النخبة لهندسة الذكاء الاصطناعي والبرمجة</h1>
        <p>البيئة التفاعلية المتكاملة لطلاب الهندسة: تطوير بايثون، تعلم الآلة، الرؤية الحاسوبية، والرياضيات التطبيقية</p>
    </div>
""", unsafe_allow_html=True)

# القائمة الجانبية المنظمة حسب الفئات
with st.sidebar:
    st.markdown("### 🔷 لوحة التحكم الهندسية")
    category = st.selectbox(
        "📂 اختر القسم الرئيسي:",
        [
            "⚡ مختبر البرمجة والذكاء الاصطناعي",
            "🤖 التعلم الآلي والرؤية الحاسوبية",
            "📐 الرياضيات والخوارزميات والبيانات",
            "🎓 التطوير الأكاديمي والاختبارات"
        ]
    )
    
    if category == "⚡ مختبر البرمجة والذكاء الاصطناعي":
        page = st.radio("اختر الأداة:", [
            "💻 محرر بايثون المباشر",
            "🧠 مصحح ومُسرّع الأكواد (Big-O)",
            "🔄 مترجم الأكواد (C++ ↔ Python)"
        ])
    elif category == "🤖 التعلم الآلي والرؤية الحاسوبية":
        page = st.radio("اختر الأداة:", [
            "📈 مختبر التعلم الآلي (ML Regression)",
            "👁️ مختبر الرؤية الحاسوبية (الصور)",
            "🔐 مختبر التشفير والأمن السيبراني"
        ])
    elif category == "📐 الرياضيات والخوارزميات والبيانات":
        page = st.radio("اختر الأداة:", [
            "🧮 محول الرياضيات إلى كود بايثون",
            "📊 مصوّر الخوارزميات (Sorting)",
            "📉 محلل البيانات الإحصائي (Data Lab)",
            "〰️ راسم الدوال الهندسية"
        ])
    else:
        page = st.radio("اختر الأداة:", [
            "📝 نظام الاختبارات التفاعلية",
            "🚀 مُولد أفكار المشاريع الهندسية",
            "📚 بنك الأكواد الذهبي"
        ])

    st.divider()
    if not api_key:
        api_key = st.text_input("🔑 أدخل مفتاح Gemini API:", type="password")
    else:
        st.success("🔵 الذكاء الاصطناعي متصل (VIP Mode)")
    st.caption("إعداد وتطوير: طالب هندسة الذكاء الاصطناعي")

# دالة الاتصال بالذكاء الاصطناعي
def ask_gemini(prompt):
    if not api_key:
        st.warning("⚠️ يرجى إضافة مفتاح Gemini API في إعدادات السيرفر أو القائمة الجانبية.")
        return None
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        st.error(f"حدث خطأ في الاتصال: {e}")
        return None

# ==========================================
# القسم 1: محرر بايثون المباشر
# ==========================================
if page == "💻 محرر بايثون المباشر":
    st.subheader("💻 بيئة تنفيذ أكواد بايثون السحابية")
    default_code = """import math

# حساب مساحة الدائرة وحجم الكرة لنصف قطر معين
r = 5
area = math.pi * (r ** 2)
volume = (4/3) * math.pi * (r ** 3)

print(f"نصف القطر: {r}")
print(f"مساحة الدائرة: {area:.2f}")
print(f"حجم الكرة: {volume:.2f}")"""
    user_code = st.text_area("محرر الأكواد (اكتب كودك هنا):", value=default_code, height=240)
    if st.button("▶️ تشغيل الكود الآن"):
        old_stdout = sys.stdout
        redirected_output = sys.stdout = io.StringIO()
        try:
            exec(user_code, {})
            sys.stdout = old_stdout
            st.success("✅ المخرجات (Output):")
            st.code(redirected_output.getvalue(), language="text")
        except Exception as e:
            sys.stdout = old_stdout
            st.error(f"❌ خطأ برمجي:\n{e}")

# ==========================================
# القسم 2: مصحح ومسرع الأكواد
# ==========================================
elif page == "🧠 مصحح ومُسرّع الأكواد (Big-O)":
    st.subheader("🧠 المساعد الذكي لتحليل الكود وتحسين الأداء")
    task = st.selectbox("المهمة المطلوبة:", [
        "اكتشاف الأخطاء وإصلاحها مع الشرح",
        "تحليل التعقيد الزمني (Big-O) وتحسين سرعة الكود",
        "شرح الكود سطراً بسطر للمبتدئين"
    ])
    code_in = st.text_area("ضع كود بايثون هنا:", height=180)
    if st.button("✨ بدء التحليل الذكي"):
        if code_in.strip():
            with st.spinner("جاري الفحص الهندسي للكود..."):
                res = ask_gemini(f"أنت دكتور جامعي في هندسة الذكاء الاصطناعي. المطلوب: {task}. اشرح بالعربية بوضوح:\n{code_in}")
                if res:
                    st.markdown(res)

# ==========================================
# القسم 3: مترجم الأكواد C++ <-> Python
# ==========================================
elif page == "🔄 مترجم الأكواد (C++ ↔ Python)":
    st.subheader("🔄 التحويل الذكي بين C++ و Python")
    direction = st.radio("اتجاه التحويل:", ["من C++ إلى Python", "من Python إلى C++"], horizontal=True)
    src_code = st.text_area("ألصق الكود المراد تحويله:", height=180)
    if st.button("⚡ ترجمة الكود وشرح الفروقات"):
        if src_code.strip():
            with st.spinner("جاري الترجمة البرمجية..."):
                res = ask_gemini(f"قم بترجمة هذا الكود {direction}. أعطني الكود المترجم بدقة، ثم اشرح أهم 3 فروقات في طريقة الكتابة بين اللغتين بالعربية:\n{src_code}")
                if res:
                    st.markdown(res)

# ==========================================
# القسم 4: مختبر التعلم الآلي التفاعلي
# ==========================================
elif page == "📈 مختبر التعلم الآلي (ML Regression)":
    st.subheader("📈 محاكاة خوارزمية الانحدار الخطي (Linear Regression)")
    st.write("تحكم في معطيات البيانات وشاهد كيف يتعلم الذكاء الاصطناعي رسم أفضل خط توقع (Best Fit Line).")
    
    col1, col2 = st.columns([1, 2])
    with col1:
        num_points = st.slider("عدد نقاط البيانات (Samples):", 20, 150, 60)
        noise = st.slider("مستوى التشتت والضوضاء (Noise):", 1, 30, 10)
        true_slope = st.slider("الميل الحقيقي للبيانات (Slope):", 1, 10, 3)
        
    with col2:
        np.random.seed(42)
        X = np.linspace(0, 10, num_points)
        y = true_slope * X + 5 + np.random.normal(0, noise, num_points)
        
        # حساب معادلة الانحدار الخطي رياضياً
        m, b = np.polyfit(X, y, 1)
        
        fig, ax = plt.subplots(figsize=(8, 4))
        fig.patch.set_facecolor('#0b1938')
        ax.set_facecolor('#060d1f')
        ax.scatter(X, y, color='#38bdf8', label='بيانات التدريب (Data)', alpha=0.8)
        ax.plot(X, m*X + b, color='#f43f5e', linewidth=2.5, label=f'توقع النموذج: y = {m:.2f}x + {b:.2f}')
        ax.tick_params(colors='white')
        ax.legend()
        ax.grid(True, linestyle='--', alpha=0.2, color='white')
        st.pyplot(fig)
        st.info(f"📐 المعادلة التي استنتجها النموذج: **y = {m:.2f}x + {b:.2f}**")

# ==========================================
# القسم 5: مختبر الرؤية الحاسوبية
# ==========================================
elif page == "👁️ مختبر الرؤية الحاسوبية (الصور)":
    st.subheader("👁️ مختبر معالجة الصور والرؤية الحاسوبية")
    uploaded = st.file_uploader("ارفع صورة لتطبيق خوارزميات المعالجة:", type=["jpg", "jpeg", "png"])
    if uploaded:
        img = Image.open(uploaded)
        flt = st.selectbox("اختر الفلتر الهندسي:", [
            "كشف الحواف (Edge Detection)",
            "التدرج الرمادي (Grayscale)",
            "عكس الألوان (Negative Invert)",
            "تنعيم الصورة (Gaussian Blur)"
        ])
      

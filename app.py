import streamlit as st
import json, hashlib, ipaddress
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import tools as tl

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
        "2. أدوات بايثون الذكية (AI Code Tools)",
        "3. الذكاء الاصطناعي والرؤية والبيانات",
        "4. الرياضيات والشبكات والتقارير"
    ])

    if domain == "1. بيئة تطوير بايثون (Python IDE)":
        tool = st.radio("اختر الأداة:", ["محرر بايثون المتوازي (Split IDE)", "مقياس سرعة الأكواد (Benchmark)", "مختبر التعبيرات النمطية (Regex)", "مُحوّل JSON و Python Dict"])
    elif domain == "2. أدوات بايثون الذكية (AI Code Tools)":
        tool = st.radio("اختر الأداة:", ["تتبع الكود خطوة بخطوة (Debugger)", "مُولّد البرمجة الكائنية (OOP)", "فاحص جودة الكود (PEP 8)", "محول الحلقات (List Comprehension)", "توليد التوثيق (Docstrings)", "تحليل التعقيد (Big-O)", "مترجم اللغات (C++ / Python)"])
    elif domain == "3. الذكاء الاصطناعي والرؤية والبيانات":
        tool = st.radio("اختر الأداة:", ["محاكي الخلية العصبية (Perceptron)", "مختبر التعلم الآلي (Regression)", "معالجة الصور والرؤية الحاسوبية", "مختبر المصفوفات الهندسية (NumPy)", "محلل البيانات الإحصائي (Pandas)"])
    else:
        tool = st.radio("اختر الأداة:", ["حل المسائل الرياضية برمجياً", "مصوّر خوارزميات الترتيب", "حاسبة الشبكات (IP Subnetting)", "مختبر التشفير (Cryptography)", "راسم الدوال الرياضية", "مُولد تقارير المختبر الجامعية", "نظام الاختبارات التفاعلية"])

    st.divider()
    if not api_key:
        api_key = st.text_input("مفتاح API:", type="password")
    else:
        st.caption("حالة الخادم: متصل وجاهز ●")

# توجيه الأدوات
if tool == "محرر بايثون المتوازي (Split IDE)":
    tl.render_split_ide()
elif tool == "مقياس سرعة الأكواد (Benchmark)":
    tl.render_benchmark()
elif tool in ["مختبر المصفوفات الهندسية (NumPy)", "محاكي الخلية العصبية (Perceptron)", "مختبر التعلم الآلي (Regression)", "معالجة الصور والرؤية الحاسوبية", "مختبر التعبيرات النمطية (Regex)", "مُحوّل JSON و Python Dict"]:
    tl.render_math_and_ai_labs(tool, api_key)

# أدوات الذكاء الاصطناعي المباشرة
elif tool in ["تتبع الكود خطوة بخطوة (Debugger)", "مُولّد البرمجة الكائنية (OOP)", "فاحص جودة الكود (PEP 8)", "محول الحلقات (List Comprehension)", "توليد التوثيق (Docstrings)", "تحليل التعقيد (Big-O)", "مترجم اللغات (C++ / Python)", "حل المسائل الرياضية برمجياً", "مُولد تقارير المختبر الجامعية"]:
    st.subheader(tool)
    user_in = st.text_area("أدخل الكود أو المطلوب هنا:", height=180)
    if st.button("تنفيذ التحليل الهندسي") and user_in.strip():
        with st.spinner("جاري المعالجة..."):
            res = tl.ask_ai(f"أنت أستاذ في هندسة الذكاء الاصطناعي. المطلوب تنفيذ مهمة ({tool}) للمدخل التالي باللغة العربية الأكاديمية مع أمثلة بايثون نظيفة:\n{user_in}", api_key)
            if res: st.markdown(res)

elif tool == "محلل البيانات الإحصائي (Pandas)":
    st.subheader("التحليل الإحصائي لمجموعات البيانات")
    csv_f = st.file_uploader("ارفع ملف CSV:", type=["csv"])
    df = pd.read_csv(csv_f) if csv_f else pd.DataFrame({"المادة": ["البرمجة", "الرياضيات", "الذكاء الاصطناعي"], "المتوسط": [84.5, 78.2, 88.0]})
    st.dataframe(df, use_container_width=True)
    st.dataframe(df.describe(), use_container_width=True)

elif tool == "مصوّر خوارزميات الترتيب":
    st.subheader("المحاكاة البصرية لخوارزمية Bubble Sort")
    nums = st.text_input("الأرقام:", value="64, 34, 25, 12, 22, 11, 90")
    if st.button("توليد الخطوات"):
        arr = [int(x.strip()) for x in nums.split(",") if x.strip()]
        steps = [arr.copy()]
        for i in range(len(arr)):
            for j in range(0, len(arr)-i-1):
                if arr[j] > arr[j+1]:
                    arr[j], arr[j+1] = arr[j+1], arr[j]
                    steps.append(arr.copy())
        st.session_state["steps"] = steps
    if "steps" in st.session_state:
        idx = st.slider("الخطوة:", 0, len(st.session_state["steps"])-1, 0)
        fig, ax = plt.subplots(figsize=(8, 3.2))
        fig.patch.set_facecolor('#090d16'); ax.set_facecolor('#030712')
        ax.bar(range(len(st.session_state["steps"][idx])), st.session_state["steps"][idx], color='#0284c7')
        ax.tick_params(colors='#94a3b8')
        st.pyplot(fig)

elif tool == "حاسبة الشبكات (IP Subnetting)":
    st.subheader("تحليل عناوين الشبكات (IPv4)")
    ip_in = st.text_input("عنوان IP:", value="192.168.1.0/24")
    if st.button("تحليل"):
        try:
            net = ipaddress.ip_network(ip_in, strict=False)
            st.markdown(f"<div class='glass-box'><b>الشبكة:</b> {net.network_address} | <b>البث:</b> {net.broadcast_address} | <b>القناع:</b> {net.netmask} | <b>الأجهزة:</b> {max(0, net.num_addresses-2)}</div>", unsafe_allow_html=True)
        except: st.error("عنوان IP غير صحيح.")

elif tool == "مختبر التشفير (Cryptography)":
    st.subheader("التشفير والتجزئة الرقمية")
    txt = st.text_input("النص:", value="AI Engineering Lab")
    sh = st.slider("الإزاحة:", 1, 25, 4)
    if txt:
        enc = "".join([chr((ord(c)-65+sh)%26+65) if c.isupper() else chr((ord(c)-97+sh)%26+97) if c.islower() else c for c in txt])
        st.write("**المشفر:**", enc)
        st.code(hashlib.sha256(txt.encode()).hexdigest(), language="text")

elif tool == "راسم الدوال الرياضية":
    st.subheader("التمثيل البياني للدوال الهندسية")
    fn = st.selectbox("الدالة:", ["Sigmoid", "ReLU", "Tanh", "sin(x)", "cos(x)"])
    x = np.linspace(-10, 10, 400)
    y = 1/(1+np.exp(-x)) if fn=="Sigmoid" else (np.maximum(0,x) if fn=="ReLU" else (np.tanh(x) if fn=="Tanh" else (np.sin(x) if fn=="sin(x)" else np.cos(x))))
    fig, ax = plt.subplots(figsize=(8, 3.5))
    fig.patch.set_facecolor('#090d16'); ax.set_facecolor('#030712')
    ax.plot(x, y, color='#38bdf8', linewidth=2.2); ax.tick_params(colors='#94a3b8')
    st.pyplot(fig)

elif tool == "نظام الاختبارات التفاعلية":
    st.subheader("بنك الاختبارات التقييمية")
    topic = st.text_input("الموضوع:", value="أساسيات بايثون")
    if st.button("توليد اختبار"):
        res = tl.ask_ai(f'أنشئ 3 أسئلة اختيار من متعدد بالعربية حول "{topic}" بصيغة JSON فقط: [{{"q": "السؤال", "options": ["أ", "ب", "ج"], "answer": "الصحيح", "explanation": "السبب"}}]', api_key)
        if res:
            try: st.session_state["quiz"] = json.loads(res.replace("```json", "").replace("```", "").strip())
            except: st.error("أعد المحاولة.")
    if "quiz" in st.session_state:
        ans = {i: st.radio(f"س{i+1}: {q['q']}", q["options"], key=f"q_{i}") for i, q in enumerate(st.session_state["quiz"])}
        if st.button("تصحيح"):
            sc = sum(1 for i, q in enumerate(st.session_state["quiz"]) if ans[i] == q["answer"])
            st.success(f"النتيجة: {sc} من {len(st.session_state['quiz'])}")
  

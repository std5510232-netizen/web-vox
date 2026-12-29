import requests
import streamlit as st
import tools as tl
import advanced_tools as adv
import pro_labs as pro
import extra_labs as ext
import multi_ide as mide
import turtle_lab as tlab

st.set_page_config(page_title="AI-Eng Hologram Studio | منتظر علي", page_icon="💠", layout="wide")

st.markdown(
    "<style>"
    "@import url('https://googleapis.com');"
    "html, body, [class*='css'] { font-family: 'Cairo', sans-serif !important; }"
    "#MainMenu, footer {visibility: hidden;} header {background: transparent !important;}"
    ".stApp { background-color: #020611; background-image: linear-gradient(rgba(0, 242, 254, 0.04) 1px, transparent 1px), linear-gradient(90deg, rgba(0, 242, 254, 0.04) 1px, transparent 1px), radial-gradient(circle at 50% 0%, rgba(14, 165, 233, 0.22), transparent 60%); background-size: 40px 40px, 40px 40px, 100% 100%; color: #f8fafc; }"
    ".main, .stTextInput, .stSelectbox, .stMarkdown, .stRadio, .stMetric, .stNumberInput { direction: rtl; text-align: right; }"
    "textarea, code, pre { direction: ltr !important; text-align: left !important; font-family: 'Courier New', monospace !important; background-color: #040b1a !important; border: 1px solid #0284c7 !important; border-radius: 8px !important; color: #00f2fe !important; }"
    ".holo-banner { background: linear-gradient(135deg, rgba(6, 18, 42, 0.88) 0%, rgba(12, 34, 74, 0.85) 100%); backdrop-filter: blur(18px); border: 1px solid rgba(0, 242, 254, 0.45); border-radius: 16px; padding: 22px 28px; margin-bottom: 16px; box-shadow: 0 0 35px rgba(0, 242, 254, 0.18), inset 0 0 20px rgba(168, 85, 247, 0.15); }"
    ".holo-badge { display: inline-block; background: rgba(0, 242, 254, 0.15); color: #00f2fe; border: 1px solid #00f2fe; padding: 2px 12px; border-radius: 20px; font-size: 0.75rem; font-weight: 700; letter-spacing: 1px; }"
    ".holo-title { font-size: 1.95rem; font-weight: 900; background: linear-gradient(90deg, #ffffff, #00f2fe, #a855f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 6px 0; }"
    ".holo-sub { color: #cbd5e1; font-size: 0.96rem; margin: 0; }"
    ".dev-credit { margin-top: 12px; display: inline-block; background: rgba(168, 85, 247, 0.18); border: 1px solid rgba(168, 85, 247, 0.5); color: #e9d5ff; padding: 4px 14px; border-radius: 8px; font-size: 0.88rem; font-weight: 700; }"
    ".stButton > button, .stFormSubmitButton > button { background: linear-gradient(90deg, #0284c7, #00c6ff) !important; color: #020611 !important; border: none !important; border-radius: 8px !important; padding: 0.5rem 1.4rem !important; font-weight: 900 !important; box-shadow: 0 0 15px rgba(0, 242, 254, 0.4) !important; }"
    "[data-testid='stSidebar'] { background-color: #030816 !important; border-left: 1px solid rgba(0, 242, 254, 0.25); }"
    ".hud-box { background: rgba(6, 18, 42, 0.75); border: 1px solid rgba(0, 242, 254, 0.35); border-right: 4px solid #00f2fe; border-radius: 10px; padding: 14px; margin-top: 10px; box-shadow: 0 4px 20px rgba(0,0,0,0.5); }"
    ".terminal-header { background: #07132c; color: #00f2fe; padding: 6px 14px; border-radius: 8px 8px 0 0; border: 1px solid #0284c7; border-bottom: none; font-size: 0.82rem; font-weight: bold; direction: ltr; text-align: left; }"
    ".footer-rights { text-align: center; padding: 14px; margin-top: 30px; border-top: 1px solid rgba(0, 242, 254, 0.2); color: #94a3b8; font-size: 0.9rem; }"
    "</style>",
    unsafe_allow_html=True
)
api_key = st.secrets.get("GEMINI_API_KEY", None)
holo_svg = "<svg width='72' height='72' viewBox='0 0 100 100'><circle cx='50' cy='50' r='44' stroke='#00f2fe' stroke-width='2' fill='none' stroke-dasharray='12 6'/><circle cx='50' cy='50' r='32' stroke='#a855f7' stroke-width='2.5' fill='none' stroke-dasharray='20 8'/><circle cx='50' cy='50' r='14' fill='#00f2fe' opacity='0.85'/></svg>"

st.markdown(
    f"<div class='holo-banner'>"
    f"<div style='display:flex; justify-content:space-between; align-items:center;'>"
    f"<div>"
    f"<span class='holo-badge'>AI-HOLOGRAM CORE v5.0 | MULTI-LANGUAGE STUDIO</span>"
    f"<h1 class='holo-title'>منصة الذكاء الاصطناعي والهندسة الرقمية</h1>"
    f"<p class='holo-sub'>بيئة تطوير سحابية متكاملة (47 أداة هندسية): برمجة متعددة اللغات، رسوم Turtle، وذكاء اصطناعي</p>"
    f"<div class='dev-credit'>⚡ تم تطوير هذا الموقع بواسطة منتظر علي</div>"
    f"</div>"
    f"<div>{holo_svg}</div>"
    f"</div></div>",
    unsafe_allow_html=True
)
import streamlit.components.v1 as components

components.html(
    """
    <div id="pwa-bar" style="display:flex; justify-content:space-between; align-items:center; background:linear-gradient(90deg, #06183a, #0e2a5c); border:1px solid #00f2fe; border-radius:12px; padding:12px 18px; font-family:'Cairo', sans-serif; direction:rtl; box-shadow: 0 0 20px rgba(0,242,254,0.25);">
        <div style="color:#f8fafc; font-size:14px; font-weight:bold;">
            💠 ثبّت منصة الذكاء الاصطناعي كتطبيق على جهازك للوصول السريع
        </div>
        <button id="install-btn" style="background:linear-gradient(90deg, #00f2fe, #0284c7); color:#020611; border:none; padding:8px 18px; border-radius:8px; font-weight:900; font-size:14px; cursor:pointer; box-shadow:0 0 12px rgba(0,242,254,0.5);">
            📲 تثبيت التطبيق الآن
        </button>
    </div>

    <script>
    // حقن إعدادات التطبيق (Manifest) في الصفحة الرئيسية تلقائياً
    const manifestData = {
        "name": "AI-Eng Hologram Studio | منتظر علي",
        "short_name": "AI Studio",
        "start_url": window.parent.location.href,
        "display": "standalone",
        "background_color": "#020611",
        "theme_color": "#00f2fe",
        "icons": [{
            "src": "https://flaticon.com",
            "sizes": "512x512",
            "type": "image/png"
        }]
    };
    const stringManifest = JSON.stringify(manifestData);
    const blob = new Blob([stringManifest], {type: 'application/json'});
    const manifestURL = URL.createObjectURL(blob);
    
    let link = window.parent.document.querySelector("link[rel='manifest']");
    if (!link) {
        link = window.parent.document.createElement('link');
        link.rel = 'manifest';
        window.parent.document.head.appendChild(link);
    }
    link.href = manifestURL;

    // التقاط حدث التثبيت المباشر من المتصفح
    let deferredPrompt;
    window.parent.addEventListener('beforeinstallprompt', (e) => {
        e.preventDefault();
        deferredPrompt = e;
    });

    document.getElementById('install-btn').addEventListener('click', async () => {
        if (deferredPrompt) {
            deferredPrompt.prompt();
            const { outcome } = await deferredPrompt.userChoice;
            if (outcome === 'accepted') {
                document.getElementById('install-btn').innerText = '✅ تم التثبيت';
            }
            deferredPrompt = null;
        } else {
            alert('لتثبيت التطبيق مباشرة: اضغط على النقاط الثلاث (⋮) في أعلى المتصفح ثم اختر (تثبيت التطبيق / Install App) أو (الإضافة إلى الشاشة الرئيسية).');
        }
    });
    </script>
    """,
    height=75
)

# زر وبطاقة تثبيت التطبيق على الشاشة الرئيسية (PWA Install Guide)
with st.expander("📲 تثبيت المنصة كتطبيق مستقل على هاتفك أو حاسوبك (App Install)"):
    st.markdown(
        "<div class='hud-box'>"
        "<h4>حوّل هذه المنصة إلى تطبيق رسمي على جهازك بضغطة واحدة:</h4>"
        "<p><b>• لمستخدمي أندرويد (Chrome):</b> اضغط على النقاط الثلاث (<b>⋮</b>) في أعلى المتصفح، ثم اختر <b>تثبيت التطبيق (Install App)</b> أو <b>الإضافة إلى الشاشة الرئيسية</b>.</p>"
        "<p><b>• لمستخدمي آيفون (Safari):</b> اضغط على أيقونة المشاركة (<b>⍐</b>) في الأسفل، ثم اختر <b>إضافة إلى الصفحة الرئيسية (Add to Home Screen)</b>.</p>"
        "<p><b>• لمستخدمي الحاسوب (Chrome / Edge):</b> اضغط على أيقونة التثبيت (<b>⊕</b>) الموجودة في أقصى يمين شريط العنوان بالأعلى.</p>"
        "</div>",
        unsafe_allow_html=True
    )

with st.expander("💬 شارك برأيك أو اقترح ميزة جديدة للموقع (تصل مباشرة إلى المطور منتظر علي)"):
    with st.form("main_page_feedback", clear_on_submit=True):
        c_name, c_type, c_rate = st.columns([1.2, 1.3, 1])
        with c_name:
            f_name = st.text_input("الاسم (اختياري):", placeholder="مثال: علي حسين")
        with c_type:
            f_type = st.selectbox("نوع الرسالة:", ["اقتراح إضافة ميزة جديدة", "إبداء رأي وتقييم", "الإبلاغ عن مشكلة"])
        with c_rate:
            f_rate = st.slider("التقييم من 5:", 1, 5, 5)
        f_msg = st.text_area("اكتب رسالتك أو تفاصيل الميزة المقترحة هنا:", height=90, placeholder="اكتب ملاحظتك لتصل فوراً إلى تيليجرام المطور...")
        if st.form_submit_button("إرسال الرسالة الآن ⚡"):
            if not f_msg.strip():
                st.warning("يرجى كتابة رسالتك أولاً قبل الإرسال.")
            else:
                token = st.secrets.get("TELEGRAM_TOKEN", "")
                chat_id = st.secrets.get("TELEGRAM_CHAT_ID", "")
                if not token or not chat_id:
                    st.error("يرجى إضافة TELEGRAM_TOKEN و TELEGRAM_CHAT_ID في إعدادات السيرفر (Secrets).")
                else:
                    tg_text = f"💠 *رسالة جديدة من الواجهة الرئيسية*\n\n👤 *المرسل:* {f_name or 'زائر مجهول'}\n📌 *النوع:* {f_type}\n⭐ *التقييم:* {f_rate} / 5\n📝 *الرسالة:*\n{f_msg}"
                    base_url = "".join(["https://", "api.", "telegram.", "org/bot"])
                    tg_url = base_url + token + "/sendMessage"
                    try:
                        resp = requests.post(tg_url, data={"chat_id": chat_id, "text": tg_text, "parse_mode": "Markdown"})
                        if resp.status_code == 200:
                            st.success("تم إرسال رسالتك بنجاح إلى تيليجرام منتظر علي! شكراً لمشاركتك.")
                            st.balloons()
                        else:
                            st.error("تعذر الإرسال، تأكد من الضغط على Start داخل البوت ومن صحة التوكن.")
                    except Exception as e:
                        st.error(f"حدث خطأ في الاتصال: {e}")

with st.sidebar:
    st.markdown("### لوحة التحكم الهولوغرافية")
    domain = st.selectbox("اختر الوحدة الهندسية:", [
        "1. بيئة التطوير الشاملة (Multi-IDE & Turtle)",
        "2. أدوات بايثون الذكية (AI Code Tools)",
        "3. الذكاء الاصطناعي وتعلم الآلة",
        "4. هندسة البيانات وقواعد SQL",
        "5. الرياضيات والإشارات والشبكات",
        "6. الأتمتة والتقارير والآراء"
    ])
    if domain == "1. بيئة التطوير الشاملة (Multi-IDE & Turtle)":
        tool = st.radio("الأداة:", ["محرر الأكواد الشامل واستوديو الويب (Multi-IDE)", "مختبر الرسوم الهندسية (Turtle Graphics)", "محرر بايثون المتوازي (Split IDE)", "مقياس سرعة الأكواد (Benchmark)", "مختبر التعبيرات النمطية (Regex)", "مُحوّل JSON و Python Dict"])
    elif domain == "2. أدوات بايثون الذكية (AI Code Tools)":
        tool = st.radio("الأداة:", ["تتبع الكود خطوة بخطوة (Debugger)", "مُولّد البرمجة الكائنية (OOP)", "فاحص جودة الكود (PEP 8)", "محول الحلقات (List Comprehension)", "توليد التوثيق (Docstrings)", "تحليل التعقيد (Big-O)", "مترجم اللغات (C++ / Python)", "مُولّد اختبارات Pytest الآلية", "مُحوّل الكود لمخطط انسيابي (Flowchart)"])
    elif domain == "3. الذكاء الاصطناعي وتعلم الآلة":
        tool = st.radio("الأداة:", ["محاكي الخلية العصبية (Perceptron)", "مختبر التعلم الآلي (Regression)", "محاكي التصنيف الذكي (KNN Classifier)", "محاكي التجميع الذكي (K-Means Clustering)", "معالجة الصور والرؤية الحاسوبية", "مختبر معالجة اللغات الطبيعية (NLP)", "محاكي الأنظمة الخبيرة (Fuzzy Logic)"])
    elif domain == "4. هندسة البيانات وقواعد SQL":
        tool = st.radio("الأداة:", ["مختبر قواعد البيانات (SQL & SQLite)", "مُولّد البيانات الاصطناعية (Dataset Generator)", "محلل البيانات الإحصائي (Pandas)", "مُحلل السلاسل الزمنية (Time Series)", "مختبر سحب البيانات (Web Scraping)"])
    elif domain == "5. الرياضيات والإشارات والشبكات":
        tool = st.radio("الأداة:", ["مختبر المصفوفات الهندسية (NumPy)", "معالجة الإشارات الرقمية (FFT & Signals)", "حل المسائل الرياضية برمجياً", "مصوّر خوارزميات الترتيب", "حاسبة الشبكات (IP Subnetting)", "مختبر التشفير (Cryptography)", "مختبر ضغط البيانات (RLE Compression)", "مختبر البوابات المنطقية (Logic Gates)", "مُحوّل أنظمة الأعداد (Number Systems)", "راسم الدوال الرياضية"])
    else:
        tool = st.radio("الأداة:", ["مُولّد بوتات تيليجرام (Telegram Bot)", "مُولّد واجهات الويب (UI Builder)", "هندسة الأوامر (Prompt Engineer)", "مُولد تقارير المختبر الجامعية", "نظام الاختبارات التفاعلية", "مستشار المشاريع والمسار المهني", "شارك برأيك واقترح ميزة (Feedback)"])

    st.divider()
    if not api_key:
        api_key = st.text_input("مفتاح API:", type="password")
    else:
        st.caption("حالة النظام: متصل وجاهز ●")
    st.info("تم تطوير هذا الموقع بواسطة منتظر علي")

if tool == "محرر الأكواد الشامل واستوديو الويب (Multi-IDE)":
    mide.render_multi_ide(api_key)
elif tool == "مختبر الرسوم الهندسية (Turtle Graphics)":
    tlab.render_turtle_lab()
elif tool == "محرر بايثون المتوازي (Split IDE)":
    tl.render_split_ide()
elif tool == "مقياس سرعة الأكواد (Benchmark)":
    tl.render_benchmark()
elif tool in ["مختبر المصفوفات الهندسية (NumPy)", "محاكي الخلية العصبية (Perceptron)", "مختبر التعلم الآلي (Regression)", "معالجة الصور والرؤية الحاسوبية", "مختبر التعبيرات النمطية (Regex)", "مُحوّل JSON و Python Dict"]:
    tl.render_math_and_ai_labs(tool, api_key)
elif tool in ["مختبر معالجة اللغات الطبيعية (NLP)", "محاكي التصنيف الذكي (KNN Classifier)", "مُولّد البيانات الاصطناعية (Dataset Generator)", "مختبر قواعد البيانات (SQL & SQLite)", "مختبر البوابات المنطقية (Logic Gates)", "مختبر ضغط البيانات (RLE Compression)"]:
    adv.render_advanced_labs(tool, api_key)
elif tool in ["معالجة الإشارات الرقمية (FFT & Signals)", "محاكي التجميع الذكي (K-Means Clustering)", "مُحوّل أنظمة الأعداد (Number Systems)", "مُحلل السلاسل الزمنية (Time Series)", "محاكي الأنظمة الخبيرة (Fuzzy Logic)", "مُولّد بوتات تيليجرام (Telegram Bot)", "مُحوّل الكود لمخطط انسيابي (Flowchart)", "مُولّد اختبارات Pytest الآلية", "هندسة الأوامر (Prompt Engineer)", "مُولّد واجهات الويب (UI Builder)", "مختبر سحب البيانات (Web Scraping)", "مستشار المشاريع والمسار المهني"]:
    pro.render_pro_labs(tool, api_key)
elif tool in ["محلل البيانات الإحصائي (Pandas)", "مصوّر خوارزميات الترتيب", "حاسبة الشبكات (IP Subnetting)", "مختبر التشفير (Cryptography)", "راسم الدوال الرياضية", "نظام الاختبارات التفاعلية", "شارك برأيك واقترح ميزة (Feedback)"]:
    ext.render_extra_labs(tool, api_key)
else:
    st.subheader(tool)
    u_in = st.text_area("أدخل الكود أو المطلوب هنا:", height=170)
    if st.button("تنفيذ التحليل") and u_in.strip():
        with st.spinner("جاري المعالجة..."):
            res = tl.ask_ai(f"نفذ مهمة ({tool}) للمدخل التالي باللغة العربية مع أمثلة بايثون:\n{u_in}", api_key)
            if res:
                st.markdown(res)

st.markdown("<div class='footer-rights'>⚡ تم تطوير هذا الموقع بواسطة <b>منتظر علي</b> | جميع الحقوق محفوظة © 2026</div>", unsafe_allow_html=True)

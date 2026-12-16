import streamlit as st
import sys
import io
from google import genai

# إعدادات الصفحة الرئيسية
st.set_page_config(page_title="مختبر بايثون والذكاء الاصطناعي", page_icon="🤖", layout="wide")

# تنسيق لدعم اللغة العربية من اليمين لليسار (RTL)
st.markdown("""
    <style>
    .main, .stTextInput, .stTextArea, .stSelectbox, .stMarkdown {
        direction: rtl;
        text-align: right;
    }
    code, pre {
        direction: ltr !important;
        text-align: left !important;
    }
    </style>
""", unsafe_allow_html=True)

# العنوان الرئيسي
st.title("🤖 مختبر بايثون والذكاء الاصطناعي الهندسي")
st.markdown("منصة تفاعلية لمساعدة طلاب هندسة الذكاء الاصطناعي على كتابة الأكواد، فهم الأخطاء، وتطبيق المفاهيم البرمجية.")

# القائمة الجانبية
with st.sidebar:
    st.header("⚙️ الإعدادات")
    api_key = st.text_input("أدخل مفتاح Gemini API:", type="password", help="احصل عليه مجاناً من Google AI Studio")
    st.divider()
    st.header("📌 أقسام المنصة")
    page = st.radio(
        "اختر الأداة:",
        ["💻 مختبر تشغيل بايثون", "🧠 المساعد الذكي للأكواد", "📚 بنك الأكواد الهندسية"]
    )
    st.divider()
    st.info("تم التطوير بواسطة طالب هندسة ذكاء اصطناعي 🚀")

# ==========================================
# القسم الأول: مختبر تشغيل بايثون المباشر
# ==========================================
if page == "💻 مختبر تشغيل بايثون":
    st.subheader("💻 اكتب كود بايثون وشغله مباشرة")
    st.write("جرب كتابة أي كود برمجي هنا (حلقات تكرارية، دوال، عمليات رياضية) واضغط على تشغيل.")
    
    default_code = """# مثال: حساب مضروب العدد (Factorial)
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print("مضروب العدد 5 هو:", factorial(5))"""

    user_code = st.text_area("محرر الأكواد:", value=default_code, height=220)
    
    if st.button("▶️ تشغيل الكود (Run)", type="primary"):
        old_stdout = sys.stdout
        redirected_output = sys.stdout = io.StringIO()
        try:
            exec(user_code, {})
            sys.stdout = old_stdout
            st.success("✅ تم التنفيذ بنجاح! النتيجة:")
            st.code(redirected_output.getvalue(), language="text")
        except Exception as e:
            sys.stdout = old_stdout
            st.error(f"❌ حدث خطأ برمجي:\n{e}")
            st.info("💡 نصيحة: انسخ هذا الكود واذهب إلى قسم (المساعد الذكي للأكواد) لمعرفة سبب الخطأ وكيفية إصلاحه!")

# ==========================================
# القسم الثاني: المساعد الذكي للأكواد (AI)
# ==========================================
elif page == "🧠 المساعد الذكي للأكواد":
    st.subheader("🧠 مُحلل ومُبسط الأكواد بالذكاء الاصطناعي")
    
    task = st.selectbox(
        "ماذا تريد من الذكاء الاصطناعي أن يفعل؟",
        [
            "إصلاح خطأ في الكود وشرح السبب",
            "شرح الكود سطراً بسطر بأسلوب مبسط",
            "توليد أسئلة اختبار قصيرة حول موضوع برمجي"
        ]
    )
    
    prompt_input = st.text_area("ضع الكود هنا (أو اكتب اسم الموضوع البرمجي إذا اخترت توليد أسئلة):", height=180)
    
    if st.button("✨ تحليل وتنفيذ بالذكاء الاصطناعي", type="primary"):
        if not api_key:
            st.warning("⚠️ يرجى إدخال مفتاح Gemini API في القائمة الجانبية أولاً لتفعيل الذكاء الاصطناعي.")
        elif not prompt_input.strip():
            st.warning("⚠️ يرجى كتابة الكود أو الموضوع أولاً.")
        else:
            with st.spinner("جاري التحليل بواسطة الذكاء الاصطناعي..."):
                try:
                    client = genai.Client(api_key=api_key)
                    full_prompt = f"""
                    أنت أستاذ جامعي مساعد في قسم هندسة الذكاء الاصطناعي.
                    المطلوب منك: {task}.
                    اشرح باللغة العربية الواضحة والبسيطة لطلاب المرحلة الأولى، وقدم أمثلة برمجية نظيفة عند الحاجة.
                    المدخل من الطالب:
                    {prompt_input}
                    """
                    response = client.models.generate_content(
                        model="gemini-2.5-flash",
                        contents=full_prompt
                    )
                    st.markdown("### 📝 النتيجة:")
                    st.markdown(response.text)
                except Exception as e:
                    st.error(f"حدث خطأ أثناء الاتصال بالذكاء الاصطناعي: {e}")

# ==========================================
# القسم الثالث: بنك الأكواد الهندسية الجاهزة
# ==========================================
elif page == "📚 بنك الأكواد الهندسية":
    st.subheader("📚 أهم الأكواد الأساسية لطلاب الهندسة")
    st.write("أكواد جاهزة ومنظمة يمكنك نسخها وتجربتها في المختبر.")
    
    tab1, tab2, tab3 = st.tabs(["🔢 الرياضيات والمصفوفات", "🔄 الحلقات والدوال", "📊 أساسيات البيانات"])
    
    with tab1:
        st.markdown("**حل معادلة من الدرجة الثانية (باستخدام مكتبة math):**")
        st.code("""import math

a, b, c = 1, -5, 6
d = (b**2) - (4*a*c)

sol1 = (-b - math.sqrt(d)) / (2*a)
sol2 = (-b + math.sqrt(d)) / (2*a)
print(f"الجذور هي: {sol1} و {sol2}")""", language="python")

    with tab2:
        st.markdown("**التحقق من الأعداد الأولية (Prime Numbers):**")
        st.code("""num = 29
is_prime = True
for i in range(2, int(num**0.5) + 1):
    if num % i == 0:
        is_prime = False
        break
print(f"هل العدد {num} أولي؟ {is_prime}")""", language="python")

    with tab3:
        st.markdown("**حساب المعدل وأعلى درجة لمجموعة طلاب:**")
        st.code("""grades = [88, 92, 79, 95, 84]
average = sum(grades) / len(grades)
print("المعدل العام:", average)
print("أعلى درجة:", max(grades))""", language="python")

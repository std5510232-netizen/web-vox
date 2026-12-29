import streamlit as st
import sys, io, re, time, json
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image, ImageOps, ImageFilter
from google import genai
import security as sec

def ask_ai(prompt, api_key):
    if not api_key:
        st.warning("يرجى تفعيل مفتاح الربط البرمجي (API Key) أولاً.")
        return None
    if len(prompt) > 8000:
        st.error("النص المدخل طويل جداً. يرجى تقليصه.")
        return None
    allowed, msg = sec.check_rate_limit("gemini_ai", cooldown=8, max_per_session=25)
    if not allowed:
        st.warning(msg)
        return None
    try:
        client = genai.Client(api_key=api_key)
        return client.models.generate_content(model="gemini-2.5-flash", contents=prompt).text
    except Exception as e:
        st.error(f"خطأ في الاتصال: {e}")
        return None

def render_split_ide():
    st.subheader("بيئة التطوير المتوازية المحصّنة (Secure Split IDE)")
    default_code = "import math\n\ndef analyze(nums):\n    avg = sum(nums) / len(nums)\n    std = math.sqrt(sum((x - avg)**2 for x in nums) / len(nums))\n    return avg, std\n\ndata = [85, 90, 78, 92, 88]\nm, s = analyze(data)\nprint(f'Data: {data}')\nprint(f'Mean: {m:.2f} | Std Dev: {s:.2f}')"
    col_code, col_out = st.columns([1.15, 0.85])
    with col_code:
        st.markdown("<div class='terminal-header'>📄 main.py (Sandboxed Editor)</div>", unsafe_allow_html=True)
        user_code = st.text_area("محرر الكود:", value=default_code, height=260, label_visibility="collapsed")
        run_btn = st.button("▶ تشغيل الكود بأمان (Run)", use_container_width=True)
    with col_out:
        st.markdown("<div class='terminal-header'>💻 Terminal Output (النتيجة المباشرة)</div>", unsafe_allow_html=True)
        old_stdout = sys.stdout
        redirected = sys.stdout = io.StringIO()
        try:
            sec.execute_sandboxed(user_code)
            sys.stdout = old_stdout
            st.code(redirected.getvalue() or "# تم التنفيذ بنجاح.", language="text")
            if run_btn:
                st.success("تم التنفيذ داخل البيئة المعزولة بنجاح.")
        except Exception as e:
            sys.stdout = old_stdout
            st.error(f"تنبيه أمني / خطأ تنفيذي:\n{e}")

def render_benchmark():
    st.subheader("مقارنة سرعة تنفيذ الأكواد (Secure Benchmark Timer)")
    c1, c2 = st.columns(2)
    with c1:
        code_a = st.text_area("الطريقة الأولى (Code A):", value="res = []\nfor i in range(5000):\n    res.append(i**2)", height=140)
    with c2:
        code_b = st.text_area("الطريقة الثانية (Code B):", value="res = [i**2 for i in range(5000)]", height=140)
    if st.button("قياس ومقارنة السرعة"):
        try:
            t0 = time.perf_counter()
            for _ in range(30):
                sec.execute_sandboxed(code_a)
            ta = (time.perf_counter() - t0) * 1000
            t1 = time.perf_counter()
            for _ in range(30):
                sec.execute_sandboxed(code_b)
            tb = (time.perf_counter() - t1) * 1000
            st.markdown(f"<div class='glass-box'><p><b>Code A:</b> {ta:.3f} ms</p><p><b>Code B:</b> {tb:.3f} ms</p></div>", unsafe_allow_html=True)
            st.success(f"الطريقة {'الثانية' if tb < ta else 'الأولى'} أسرع بمقدار {max(ta, tb) / max(min(ta, tb), 0.0001):.2f} مرة!")
        except Exception as e:
            st.error(f"تنبيه: {e}")

def render_math_and_ai_labs(tool, api_key):
    if tool == "مختبر المصفوفات الهندسية (NumPy)":
        st.subheader("العمليات الجبرية على المصفوفات (NumPy)")
        c1, c2 = st.columns(2)
        with c1:
            a11 = st.number_input("A[0,0]:", value=2.0)
            a12 = st.number_input("A[0,1]:", value=1.0)
            a21 = st.number_input("A[1,0]:", value=5.0)
            a22 = st.number_input("A[1,1]:", value=3.0)
        with c2:
            op = st.selectbox("العملية:", ["المحدد (Determinant)", "المعكوس (Inverse)", "المنقول (Transpose)", "القيم الذاتية (Eigenvalues)"])
        A = np.array([[a11, a12], [a21, a22]])
        st.code(str(A), language="text")
        if "Determinant" in op: st.info(f"det(A) = {np.linalg.det(A):.4f}")
        elif "Inverse" in op:
            try: st.code(str(np.linalg.inv(A)), language="text")
            except: st.error("المصفوفة مفردة وليس لها معكوس.")
        elif "Transpose" in op: st.code(str(A.T), language="text")
        else: st.code(str(np.linalg.eig(A)[0]), language="text")

    elif tool == "محاكي الخلية العصبية (Perceptron)":
        st.subheader("محاكاة الخلية العصبية الاصطناعية")
        c1, c2, c3 = st.columns(3)
        with c1:
            x1 = st.number_input("X1:", value=1.0)
            w1 = st.slider("W1:", -2.0, 2.0, 0.8)
        with c2:
            x2 = st.number_input("X2:", value=0.5)
            w2 = st.slider("W2:", -2.0, 2.0, -0.4)
        with c3:
            b = st.slider("Bias:", -2.0, 2.0, 0.2)
            fn = st.selectbox("التنشيط:", ["Sigmoid", "ReLU", "Step"])
        z = (x1 * w1) + (x2 * w2) + b
        out = 1/(1+np.exp(-z)) if fn=="Sigmoid" else (max(0.0, z) if fn=="ReLU" else (1.0 if z>=0 else 0.0))
        st.markdown(f"<div class='glass-box'><b>Z = {z:.4f}</b> | <b>Output ({fn}) = {out:.4f}</b></div>", unsafe_allow_html=True)

    elif tool == "مختبر التعلم الآلي (Regression)":
        st.subheader("محاكاة الانحدار الخطي (Linear Regression)")
        n = st.slider("العينات:", 20, 150, 60)
        noise = st.slider("التشتت:", 1, 30, 8)
        np.random.seed(42)
        X = np.linspace(0, 10, n)
        y = 3 * X + 5 + np.random.normal(0, noise, n)
        m, b = np.polyfit(X, y, 1)
        fig, ax = plt.subplots(figsize=(8, 3.5))
        fig.patch.set_facecolor('#090d16'); ax.set_facecolor('#030712')
        ax.scatter(X, y, color='#38bdf8', alpha=0.8)
        ax.plot(X, m*X + b, color='#f43f5e', linewidth=2.2, label=f'y = {m:.2f}x + {b:.2f}')
        ax.tick_params(colors='#94a3b8'); ax.legend()
        st.pyplot(fig)

    elif tool == "معالجة الصور والرؤية الحاسوبية":
        st.subheader("مختبر الرؤية الحاسوبية (Computer Vision)")
        up = st.file_uploader("ارفع صورة (الحد الأقصى 5MB):", type=["jpg", "jpeg", "png"])
        if up:
            if up.size > 5 * 1024 * 1024:
                st.error("حجم الصورة يتجاوز الحد المسموح (5 ميجابايت).")
            else:
                img = Image.open(up)
                img.thumbnail((1200, 1200))
                flt = st.selectbox("الفلتر:", ["كشف الحواف (Edge Detection)", "التدرج الرمادي (Grayscale)", "عكس الألوان"])
                c1, c2 = st.columns(2)
                c1.image(img, caption="الأصلية", use_container_width=True)
                res = img.convert("L").filter(ImageFilter.FIND_EDGES) if "Edge" in flt else (ImageOps.grayscale(img) if "Grayscale" in flt else ImageOps.invert(img.convert("RGB")))
                c2.image(res, caption="المعالجة", use_container_width=True)

    elif tool == "مختبر التعبيرات النمطية (Regex)":
        st.subheader("استخراج البيانات من النصوص (Regex)")
        pat = st.text_input("نمط البحث:", value=r"[\w.-]+@[\w.-]+\.\w+")
        txt = st.text_area("النص:", value="للتواصل: ahmed.ai@univ.edu.iq أو ali_dev@gmail.com")
        if st.button("استخراج"):
            if len(pat) > 200 or len(txt) > 3000:
                st.error("النمط أو النص طويل جداً.")
            else:
                try: st.code(str(re.findall(pat, txt)), language="python")
                except Exception as e: st.error(f"خطأ: {e}")

    elif tool == "مُحوّل JSON و Python Dict":
        st.subheader("التحويل بين JSON وقواميس بايثون")
        j_in = st.text_area("JSON:", value='{"student": "Zaid", "dept": "AI", "skills": ["Python", "ML"]}')
        if st.button("تحويل"):
            if len(j_in) > 5000:
                st.error("حجم بيانات JSON كبير جداً.")
            else:
                try:
                    p = json.loads(j_in)
                    st.code(f"data = {repr(p)}", language="python")
                    st.json(p)
                except Exception as e: st.error(f"خطأ: {e}")

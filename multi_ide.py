import streamlit as st
import streamlit.components.v1 as components
import sys, io
import tools as tl
import security as sec

def render_multi_ide(api_key):
    st.subheader("بيئة التطوير المتكاملة المحصّنة (Secure Multi-Language & Web IDE)")
    mode = st.radio(
        "اختر وضع التطوير:",
        ["🌐 استوديو الويب الحي (HTML + CSS + JS)", "⚡ محرر اللغات الشامل (Python, Java, C++, JS)"],
        horizontal=True
    )

    if "استوديو الويب" in mode:
        col_edit, col_view = st.columns([1, 1])
        with col_edit:
            t_html, t_css, t_js = st.tabs(["HTML", "CSS", "JavaScript"])
            with t_html:
                html_code = st.text_area("HTML:", value="<div class='card'>\n  <h2>مرحباً بك في استوديو منتظر علي</h2>\n  <p>جرب تعديل الكود وشاهد النتيجة فوراً!</p>\n  <button onclick='sayHi()'>اضغط هنا</button>\n</div>", height=180)
            with t_css:
                css_code = st.text_area("CSS:", value="body { background: #040b1a; color: white; font-family: sans-serif; display: flex; justify-content: center; padding-top: 30px; }\n.card { background: #0f172a; border: 2px solid #00f2fe; padding: 20px; border-radius: 12px; text-align: center; }\(\nbutton { background: #00f2fe; border: none; padding: 8px 16px; border-radius: 6px; font-weight: bold; cursor: pointer; }\)", height=180)
            with t_js:
                js_code = st.text_area("JS:", value="function sayHi() {\n  alert('تم تشغيل كود JavaScript بنجاح!');\n}", height=180)

        with col_view:
            st.markdown("<div class='terminal-header'>🖥️ Live Browser Preview (المعاينة الحية)</div>", unsafe_allow_html=True)
            if len(html_code) + len(css_code) + len(js_code) > 15000:
                st.error("حجم كود الويب يتجاوز الحد المسموح به (15,000 حرف).")
            else:
                full_web = f"<style>{css_code}</style>{html_code}<script>{js_code}</script>"
                components.html(full_web, height=280, scrolling=True)

    else:
        lang = st.selectbox("اختر لغة البرمجة:", ["Python", "Java", "C++", "JavaScript (Node.js)", "C#", "PHP"])
        samples = {
            "Python": "def greet(name):\n    return f'Hello {name} from Python!'\n\nprint(greet('AI Engineer'))",
            "Java": "public class Main {\n    public static void main(String[] args) {\n        System.out.println(\"Hello from Java!\");\n    }\n}",
            "C++": "#include <iostream>\nusing namespace std;\n\nint main() {\n    cout << \"Hello from C++!\" << endl;\n    return 0;\n}",
            "JavaScript (Node.js)": "const nums = [10, 20, 30];\nconsole.log('Sum:', nums.reduce((a, b) => a + b, 0));",
            "C#": "using System;\nclass Program {\n    static void Main() {\n        Console.WriteLine(\"Hello from C#!\");\n    }\n}",
            "PHP": "<?php\n\(name = 'Muntadher';\necho 'Hello ' .\)name;\n?>"
        }
        c_code, c_term = st.columns([1.15, 0.85])
        with c_code:
            st.markdown(f"<div class='terminal-header'>📄 main.{lang.lower().split()[0]} (Sandboxed Editor)</div>", unsafe_allow_html=True)
            code_val = st.text_area("الكود:", value=samples[lang], height=240, label_visibility="collapsed")
            run_btn = st.button("▶ تشغيل الكود بأمان (Run)", use_container_width=True)
        with c_term:
            st.markdown("<div class='terminal-header'>💻 Console Output (المخرجات)</div>", unsafe_allow_html=True)
            if lang == "Python":
                old_out = sys.stdout
                buf = sys.stdout = io.StringIO()
                try:
                    sec.execute_sandboxed(code_val)
                    sys.stdout = old_out
                    st.code(buf.getvalue() or "# تم التنفيذ داخل البيئة المعزولة بنجاح.", language="text")
                except Exception as e:
                    sys.stdout = old_out
                    st.error(f"تنبيه أمني / خطأ:\n{e}")
            else:
                if run_btn and code_val.strip():
                    if len(code_val) > 4000:
                        st.error("حجم الكود يتجاوز الحد المسموح به (4000 حرف).")
                    else:
                        with st.spinner(f"جاري تنفيذ كود {lang}..."):
                            prompt = f"Act as a strict {lang} compiler and runtime terminal. Execute this code and return ONLY the exact console output (or exact compiler error message if invalid), nothing else:\n\n{code_val}"
                            out = tl.ask_ai(prompt, api_key)
                            if out:
                                st.code(out.replace("```", "").strip(), language="text")
                else:
                    st.code("# اضغط على (تشغيل الكود) لعرض المخرجات هنا...", language="text")

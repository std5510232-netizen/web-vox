import requests
import streamlit as st
import json, hashlib, ipaddress
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import tools as tl

def render_extra_labs(tool, api_key):
    if tool == "محلل البيانات الإحصائي (Pandas)":
        st.subheader("التحليل الإحصائي لمجموعات البيانات")
        csv_f = st.file_uploader("ارفع ملف CSV:", type=["csv"])
        df = pd.read_csv(csv_f) if csv_f else pd.DataFrame({"المادة": ["البرمجة", "الرياضيات", "الذكاء الاصطناعي"], "المتوسط": [85, 79, 91]})
        st.dataframe(df, use_container_width=True)
        st.dataframe(df.describe(), use_container_width=True)

    elif tool == "مصوّر خوارزميات الترتيب":
        st.subheader("المحاكاة البصرية لخوارزمية Bubble Sort")
        nums = st.text_input("الأرقام:", value="64, 34, 25, 12, 22, 11, 90")
        if st.button("توليد الخطوات"):
            arr = [int(x.strip()) for x in nums.split(",") if x.strip()]
            steps = [arr.copy()]
            for i in range(len(arr)):
                for j in range(0, len(arr) - i - 1):
                    if arr[j] > arr[j + 1]:
                        arr[j], arr[j + 1] = arr[j + 1], arr[j]
                        steps.append(arr.copy())
            st.session_state["steps"] = steps
        if "steps" in st.session_state:
            idx = st.slider("الخطوة:", 0, len(st.session_state["steps"]) - 1, 0)
            fig, ax = plt.subplots(figsize=(8, 3.2))
            fig.patch.set_facecolor('#040914')
            ax.set_facecolor('#020611')
            ax.bar(range(len(st.session_state["steps"][idx])), st.session_state["steps"][idx], color='#00f2fe')
            ax.tick_params(colors='#94a3b8')
            st.pyplot(fig)

    elif tool == "حاسبة الشبكات (IP Subnetting)":
        st.subheader("تحليل عناوين الشبكات (IPv4)")
        ip_in = st.text_input("عنوان IP:", value="192.168.1.0/24")
        if st.button("تحليل"):
            try:
                net = ipaddress.ip_network(ip_in, strict=False)
                st.markdown(f"<div class='hud-box'><b>الشبكة:</b> {net.network_address} | <b>البث:</b> {net.broadcast_address} | <b>القناع:</b> {net.netmask} | <b>الأجهزة:</b> {max(0, net.num_addresses-2)}</div>", unsafe_allow_html=True)
            except Exception:
                st.error("عنوان IP غير صحيح.")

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
        fig.patch.set_facecolor('#040914')
        ax.set_facecolor('#020611')
        ax.plot(x, y, color='#00f2fe', linewidth=2.2)
        ax.tick_params(colors='#94a3b8')
        st.pyplot(fig)

    elif tool == "نظام الاختبارات التفاعلية":
        st.subheader("بنك الاختبارات التقييمية")
        topic = st.text_input("الموضوع:", value="أساسيات بايثون")
        if st.button("توليد اختبار"):
            res = tl.ask_ai(f'أنشئ 3 أسئلة اختيار من متعدد بالعربية حول "{topic}" بصيغة JSON فقط: [{{"q": "السؤال", "options": ["أ", "ب", "ج"], "answer": "الصحيح", "explanation": "السبب"}}]', api_key)
            if res:
                try:
                    st.session_state["quiz"] = json.loads(res.replace("```json", "").replace("```", "").strip())
                except Exception:
                    st.error("أعد المحاولة.")
        if "quiz" in st.session_state:
            ans = {i: st.radio(f"س{i+1}: {q['q']}", q["options"], key=f"q_{i}") for i, q in enumerate(st.session_state["quiz"])}
            if st.button("تصحيح"):
                sc = sum(1 for i, q in enumerate(st.session_state["quiz"]) if ans[i] == q["answer"])
                st.success(f"النتيجة: {sc} من {len(st.session_state['quiz'])}")

    elif tool == "شارك برأيك واقترح ميزة (Feedback)":
        st.subheader("بوابة الآراء والمقترحات المباشرة")
        st.write("اكتب تقييمك أو اقترح ميزة جديدة، وستصل رسالتك فوراً إلى حساب المطور (منتظر علي) على تيليجرام.")
        
        with st.form("telegram_feedback", clear_on_submit=True):
            sender_name = st.text_input("الاسم (اختياري):", placeholder="مثال: علي حسين")
            msg_type = st.selectbox("نوع الرسالة:", ["اقتراح إضافة ميزة جديدة", "إبداء رأي وتقييم للمنصة", "الإبلاغ عن خطأ برمجي"])
            rating = st.slider("تقييمك للمنصة من 5 نجوم:", 1, 5, 5)
            message = st.text_area("تفاصيل الرسالة أو الميزة المقترحة:", height=140, placeholder="اكتب رسالتك هنا...")
            
            if st.form_submit_button("إرسال إلى تيليجرام المطور ⚡"):
                if not message.strip():
                    st.warning("يرجى كتابة رسالتك قبل الإرسال.")
                else:
                    token = st.secrets.get("TELEGRAM_TOKEN", "")
                    chat_id = st.secrets.get("TELEGRAM_CHAT_ID", "")
                    if not token or not chat_id:
                        st.error("يرجى ضبط TELEGRAM_TOKEN و TELEGRAM_CHAT_ID في إعدادات السيرفر (Secrets).")
                    else:
                        text = (
                            f"💠 *رسالة جديدة من منصة الذكاء الاصطناعي*\n\n"
                            f"👤 *المرسل:* {sender_name or 'زائر مجهول'}\n"
                            f"📌 *النوع:* {msg_type}\n"
                            f"⭐ *التقييم:* {rating} / 5\n"
                            f"📝 *الرسالة:*\n{message}"
                        )
                        url = f"https://telegram.org{token}/sendMessage"
                        try:
                            r = requests.post(url, data={"chat_id": chat_id, "text": text, "parse_mode": "Markdown"})
                            if r.status_code == 200:
                                st.success("تم إرسال رسالتك بنجاح إلى تيليجرام منتظر علي! شكراً لك.")
                                st.balloons()
                            else:
                                st.error("فشل الإرسال، تأكد من الضغط على Start داخل البوت ومن صحة التوكن.")
                        except Exception as e:
                            st.error(f"خطأ في الاتصال: {e}")

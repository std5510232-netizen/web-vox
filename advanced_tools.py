import streamlit as st
import sqlite3, json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import tools as tl

def render_advanced_labs(tool, api_key):
    if tool == "مختبر معالجة اللغات الطبيعية (NLP)":
        st.subheader("تحليل النصوص والمشاعر والكلمات المفتاحية (NLP)")
        txt = st.text_area("أدخل النص للتحليل (عربي أو إنجليزي):", value="البرمجة بلغة بايثون ممتعة ومفيدة جداً في هندسة الذكاء الاصطناعي.")
        if st.button("تحليل النص برمجياً") and txt.strip():
            words = txt.split()
            st.markdown(f"<div class='hud-box'><b>عدد الكلمات:</b> {len(words)} | <b>عدد الأحرف:</b> {len(txt)}</div>", unsafe_allow_html=True)
            res = tl.ask_ai(f"قم بتحليل المشاعر (Sentiment) واستخراج الكلمات المفتاحية (Keywords) مع كود بايثون مبسط للنص التالي:\n{txt}", api_key)
            if res: st.markdown(res)

    elif tool == "محاكي التصنيف الذكي (KNN Classifier)":
        st.subheader("محاكاة خوارزمية أقرب الجيران (K-Nearest Neighbors)")
        c1, c2 = st.columns([1, 2])
        with c1:
            px = st.slider("إحداثي X للنقطة الجديدة:", 0.0, 10.0, 5.0)
            py = st.slider("إحداثي Y للنقطة الجديدة:", 0.0, 10.0, 5.0)
            k = st.slider("عدد الجيران (K):", 1, 7, 3, step=2)
        with c2:
            np.random.seed(10)
            g1 = np.random.randn(15, 2) + [2.5, 2.5]
            g2 = np.random.randn(15, 2) + [7.5, 7.5]
            pts = np.vstack([g1, g2])
            labels = np.array([0]*15 + [1]*15)
            dists = np.linalg.norm(pts - np.array([px, py]), axis=1)
            nearest = labels[np.argsort(dists)[:k]]
            pred = "الفئة A (السماوية)" if np.sum(nearest == 0) > np.sum(nearest == 1) else "الفئة B (البنفسجية)"
            fig, ax = plt.subplots(figsize=(7, 3.4))
            fig.patch.set_facecolor('#040914'); ax.set_facecolor('#020611')
            ax.scatter(g1[:,0], g1[:,1], color='#00f2fe', label='Class A')
            ax.scatter(g2[:,0], g2[:,1], color='#a855f7', label='Class B')
            ax.scatter([px], [py], color='#f43f5e', s=140, marker='*', label='New Point')
            ax.tick_params(colors='#94a3b8'); ax.legend()
            st.pyplot(fig)
            st.success(f"قرار الخوارزمية (K={k}): النقطة تنتمي إلى **{pred}**")

    elif tool == "مُولّد البيانات الاصطناعية (Dataset Generator)":
        st.subheader("توليد بيانات اصطناعية للتدريب وتحميلها كملف CSV")
        rows = st.slider("عدد الصفوف:", 10, 200, 30)
        if st.button("توليد جدول البيانات"):
            np.random.seed(42)
            df = pd.DataFrame({
                "Student_ID": range(1001, 1001 + rows),
                "Study_Hours": np.round(np.random.uniform(1, 10, rows), 1),
                "Python_Score": np.random.randint(55, 100, rows),
                "AI_Score": np.random.randint(60, 100, rows)
            })
            st.dataframe(df, use_container_width=True)
            st.download_button("تحميل البيانات بصيغة CSV", df.to_csv(index=False).encode('utf-8'), "ai_dataset.csv", "text/csv")

    elif tool == "مختبر قواعد البيانات (SQL & SQLite)":
        st.subheader("تنفيذ استعلامات SQL مباشرة داخل بايثون")
        query = st.text_area("اكتب استعلام SQL:", value="SELECT name, grade FROM students WHERE grade >= 85 ORDER BY grade DESC;", height=100)
        if st.button("تشغيل الاستعلام"):
            try:
                conn = sqlite3.connect(":memory:")
                conn.execute("CREATE TABLE students (id INT, name TEXT, grade INT)")
                conn.executemany("INSERT INTO students VALUES (?, ?, ?)", [(1, "Ali", 92), (2, "Zainab", 88), (3, "Omar", 76), (4, "Noor", 95)])
                res_df = pd.read_sql_query(query, conn)
                st.dataframe(res_df, use_container_width=True)
            except Exception as e:
                st.error(f"خطأ في صيغة SQL: {e}")

    elif tool == "مختبر البوابات المنطقية (Logic Gates)":
        st.subheader("محاكاة البوابات المنطقية الرقمية (Digital Logic)")
        c1, c2, c3 = st.columns(3)
        with c1: a = st.selectbox("المدخل A:", [0, 1])
        with c2: b = st.selectbox("المدخل B:", [0, 1])
        with c3: gate = st.selectbox("البوابة:", ["AND", "OR", "XOR", "NAND", "NOR"])
        res = (a & b) if gate=="AND" else ((a | b) if gate=="OR" else ((a ^ b) if gate=="XOR" else (int(not(a & b)) if gate=="NAND" else int(not(a | b)))))
        st.markdown(f"<div class='hud-box'><h4>مدخلات ({a}, {b}) عبر بوابة {gate} ➔ المخرج = <b>{res}</b></h4></div>", unsafe_allow_html=True)

    elif tool == "مختبر ضغط البيانات (RLE Compression)":
        st.subheader("خوارزمية ضغط النصوص والبيانات (Run-Length Encoding)")
        raw = st.text_input("أدخل نصاً متكرراً لضغطه:", value="AAAAABBBCCDAAEEEEEEE")
        if raw:
            comp = ""
            i = 0
            while i < len(raw):
                count = 1
                while i + 1 < len(raw) and raw[i] == raw[i+1]:
                    count += 1; i += 1
                comp += f"{raw[i]}{count}"; i += 1
            ratio = (1 - len(comp)/max(len(raw), 1)) * 100
            st.markdown(f"<div class='hud-box'><b>النص المضغوط:</b> <code>{comp}</code> | <b>نسبة التوفير:</b> {ratio:.1f}%</div>", unsafe_allow_html=True)
      

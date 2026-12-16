import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import tools as tl

def render_pro_labs(tool, api_key):
    if tool == "معالجة الإشارات الرقمية (FFT & Signals)":
        st.subheader("تحليل الترددات وتحويل فورييه السريع (DSP & FFT)")
        freq = st.slider("تردد الإشارة (Hz):", 1, 20, 5)
        noise_lvl = st.slider("مستوى الضوضاء:", 0.0, 1.5, 0.4)
        t = np.linspace(0, 1, 300)
        sig = np.sin(2 * np.pi * freq * t) + np.random.normal(0, noise_lvl, 300)
        fig, ax = plt.subplots(figsize=(8, 3.2))
        fig.patch.set_facecolor('#040914')
        ax.set_facecolor('#020611')
        ax.plot(t, sig, color='#00f2fe', linewidth=1.6)
        ax.set_title("الإشارة الرقمية في المجال الزمني", color='white')
        ax.tick_params(colors='#94a3b8')
        st.pyplot(fig)

    elif tool == "محاكي التجميع الذكي (K-Means Clustering)":
        st.subheader("التعلم غير الخاضع للإشراف (K-Means Clustering)")
        k_clusters = st.slider("عدد المجموعات (K Clusters):", 2, 5, 3)
        np.random.seed(42)
        c1 = np.random.randn(25, 2) + np.array([2.0, 2.0])
        c2 = np.random.randn(25, 2) + np.array([7.0, 7.0])
        c3 = np.random.randn(25, 2) + np.array([2.0, 8.0])
        data = np.vstack([c1, c2, c3])
        centroids = data[np.random.choice(len(data), k_clusters, replace=False)]
        for _ in range(8):
            labels = np.argmin(np.linalg.norm(data[:, None] - centroids, axis=2), axis=1)
            centroids = np.array([data[labels == i].mean(axis=0) for i in range(k_clusters)])
        fig, ax = plt.subplots(figsize=(7, 3.4))
        fig.patch.set_facecolor('#040914')
        ax.set_facecolor('#020611')
        ax.scatter(data[:, 0], data[:, 1], c=labels, cmap='cool', alpha=0.85)
        ax.scatter(centroids[:, 0], centroids[:, 1], color='#f43f5e', s=180, marker='X', label='Centroids')
        ax.tick_params(colors='#94a3b8')
        ax.legend()
        st.pyplot(fig)

    elif tool == "مُحوّل أنظمة الأعداد (Number Systems)":
        st.subheader("التحويل الفوري بين الأنظمة الرقمية (Binary / Hex / Octal)")
        num = st.number_input("أدخل رقماً عشرياً صحيحاً (Decimal):", min_value=0, value=42, step=1)
        st.markdown(
            f"<div class='hud-box'>"
            f"<p><b>النظام الثنائي (Binary):</b> <code>{bin(num)[2:]}</code></p>"
            f"<p><b>النظام الثماني (Octal):</b> <code>{oct(num)[2:]}</code></p>"
            f"<p><b>النظام السادس عشري (Hexadecimal):</b> <code>{hex(num)[2:].upper()}</code></p>"
            f"</div>",
            unsafe_allow_html=True
        )

    elif tool == "مُحلل السلاسل الزمنية (Time Series)":
        st.subheader("التنبؤ بالسلاسل الزمنية (Moving Average Forecasting)")
        window = st.slider("حجم نافذة المتوسط المتحرك (Window):", 2, 10, 4)
        np.random.seed(7)
        series = np.cumsum(np.random.randn(50)) + 50
        ma = np.convolve(series, np.ones(window)/window, mode='valid')
        fig, ax = plt.subplots(figsize=(8, 3.3))
        fig.patch.set_facecolor('#040914')
        ax.set_facecolor('#020611')
        ax.plot(series, color='#64748b', label='البيانات الفعلية')
        ax.plot(range(window-1, 50), ma, color='#00f2fe', linewidth=2.2, label='خط الاتجاه والتنبؤ')
        ax.tick_params(colors='#94a3b8')
        ax.legend()
        st.pyplot(fig)

    elif tool == "محاكي الأنظمة الخبيرة (Fuzzy Logic)":
        st.subheader("نظام التحكم الذكي بالمنطق الضبابي (Smart Cooling System)")
        temp = st.slider("درجة حرارة الغرفة (°C):", 15, 45, 28)
        humidity = st.slider("نسبة الرطوبة (%):", 10, 90, 50)
        fan_speed = min(100, max(0, int((temp - 18) * 3.2 + (humidity - 30) * 0.4)))
        st.markdown(f"<div class='hud-box'><h4>قرار النظام الخبير: تشغيل التبريد بنسبة <b>{fan_speed}%</b></h4></div>", unsafe_allow_html=True)

    elif tool in ["مُولّد بوتات تيليجرام (Telegram Bot)", "مُحوّل الكود لمخطط انسيابي (Flowchart)", "مُولّد اختبارات Pytest الآلية", "هندسة الأوامر (Prompt Engineer)", "مُولّد واجهات الويب (UI Builder)", "مختبر سحب البيانات (Web Scraping)", "مستشار المشاريع والمسار المهني"]:
        st.subheader(tool)
        user_q = st.text_area("اكتب وصف المطلوب أو الكود هنا:", height=160)
        if st.button("تنفيذ وتوليد الحل الهندسي") and user_q.strip():
            with st.spinner("جاري المعالجة الهندسية..."):
                res = tl.ask_ai(f"أنت مهندس ذكاء اصطناعي خبير. المطلوب تنفيذ ({tool}) للمدخل التالي باللغة العربية مع كود بايثون نظيف وجاهز:\n{user_q}", api_key)
                if res:
                    st.markdown(res)
      

import streamlit as st
import pandas as pd
import numpy as np

# تنظیمات صفحه
st.set_page_config(page_title="پنل دلفی و AHP - دور سوم", layout="wide")

# --- مدیریت فایل‌ها و داده‌ها ---
if 'data' not in st.session_state:
    st.session_state.data = {}

# --- بخش مدیریت (Admin) ---
def admin_panel():
    st.sidebar.title("پنل مدیریت")
    admin_pass = st.sidebar.text_input("رمز عبور مدیر", type="password")
    if admin_pass == "admin123":
        st.header("مدیریت پرسشنامه")
        
        # ۱. آپلود فایل اکسل دور دوم
        uploaded_file = st.file_uploader("آپلود اکسل دور دوم (گویه‌ها و نتایج)", type=["xlsx"])
        if uploaded_file:
            st.session_state.df_r2 = pd.read_excel(uploaded_file)
            st.success("داده‌ها با موفقیت بارگذاری شد.")

        # ۲. مدیریت گویه‌ها
        if 'df_r2' in st.session_state:
            st.subheader("ویرایش گویه‌ها")
            edited_df = st.data_editor(st.session_state.df_r2)
            if st.button("ذخیره تغییرات گویه‌ها"):
                st.session_state.df_r2 = edited_df

        # ۳. تنظیمات AHP
        st.subheader("تنظیمات AHP")
        factors = st.text_area("عامل‌های AHP (هر خط یک عامل)", "عامل ۱\nعامل ۲\nعامل ۳").split('\n')
        st.session_state.factors = [f for f in factors if f.strip() != ""]
        
        # ۴. گزارش‌گیری
        st.subheader("خروجی نتایج")
        if st.button("تولید فایل اکسل نهایی"):
            # منطق تجمیع پاسخ‌ها و محاسبات در اینجا قرار می‌گیرد
            st.write("فایل آماده دانلود است (شبیه‌سازی)")

# --- بخش پاسخگو (Expert) ---
def expert_panel():
    st.title("پرسشنامه تخصصی دلفی و AHP - دور سوم")
    
    # اطلاعات هویتی
    with st.expander("اطلاعات شناسایی", expanded=True):
        col1, col2 = st.columns(2)
        name = col1.text_input("نام و نام خانوادگی")
        email = col2.text_input("ایمیل")
        phone = col1.text_input("شماره تماس")
        expert_id = col2.text_input("کد خبره (ID اختصاصی برای فراخوانی پاسخ قبلی)")

    if not expert_id:
        st.warning("لطفاً کد خبره خود را وارد کنید تا پاسخ‌های دور قبل شما نمایش داده شود.")
        return

    # مقدمه
    st.info("راهنما: در این مرحله میانه نظرات و پاسخ قبلی شما نمایش داده شده است. لطفا با توجه به آن‌ها نظر نهایی خود را اعلام کنید.")

    # نمایش سوالات دلفی (لیکرت ۹ تایی با چک‌باکس)
    if 'df_r2' in st.session_state:
        st.header("بخش اول: نظرسنجی دلفی")
        user_data = st.session_state.df_r2[st.session_state.df_r2['ID'] == int(expert_id)]
        
        responses = {}
        for index, row in user_data.iterrows():
            st.markdown(f"**گویه {row['Question_ID']}:** {row['Question_Text']}")
            st.caption(f"📊 میانه کل دور قبل: {row['Previous_Median']} | 👤 پاسخ قبلی شما: {row['Your_Previous_Score']}")
            
            # ایجاد ردیف چک‌باکس (۱ تا ۹)
            cols = st.columns(9)
            selection = None
            for i in range(1, 10):
                if cols[i-1].checkbox(str(i), key=f"q_{row['Question_ID']}_{i}"):
                    selection = i
            responses[row['Question_ID']] = selection
            st.divider()

    # بخش AHP
    st.header("بخش دوم: مقایسات زوجی (AHP)")
    st.write("راهنما: اعداد ۱ تا ۹ نشان‌دهنده میزان برتری عامل سطر نسبت به ستون است.")
    
    factors = st.session_state.get('factors', [f"عامل {i}" for i in range(1, 9)])
    n = len(factors)
    matrix = np.ones((n, n))
    
    for i in range(n):
        for j in range(i + 1, n):
            score = st.select_slider(
                f"مقایسه '{factors[i]}' در برابر '{factors[j]}'",
                options=[9, 8, 7, 6, 5, 4, 3, 2, 1, 1/2, 1/3, 1/4, 1/5, 1/6, 1/7, 1/8, 1/9],
                value=1,
                format_func=lambda x: f"{x}" if x >= 1 else f"1/{int(1/x)}",
                key=f"ahp_{i}_{j}"
            )
            matrix[i, j] = score
            matrix[j, i] = 1 / score

    if st.button("ذخیره و ارسال نهایی"):
        st.success("پاسخ‌های شما با موفقیت ثبت شد.")
        # در اینجا متد ذخیره در دیتابیس یا فایل اکسل پیاده می‌شود

# --- اجرای برنامه ---
page = st.sidebar.selectbox("انتخاب بخش", ["ورود خبره", "پنل مدیریت"])
if page == "پنل مدیریت":
    admin_panel()
else:
    expert_panel()

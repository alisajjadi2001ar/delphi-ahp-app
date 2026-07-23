import streamlit as st
import pandas as pd
import numpy as np
import os

# فایل ذخیره پاسخ‌ها
DATA_FILE = "responses.csv"

def save_data(df):
    df.to_csv(DATA_FILE, index=False)

def load_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame()

# --- بخش اصلی برنامه ---
st.set_page_config(page_title="پنل دلفی دور سوم", layout="wide")

# منوی مدیریت در سایدبار
menu = st.sidebar.selectbox("منو", ["ورود خبره", "پنل مدیریت"])

if menu == "پنل مدیریت":
    st.header("مدیریت سیستم")
    admin_pw = st.text_input("رمز عبور مدیر", type="password")
    if admin_pw == "admin123":
        st.subheader("دانلود نتایج نهایی")
        current_data = load_data()
        st.dataframe(current_data)
        
        # خروجی اکسل
        if not current_data.empty:
            st.download_button("دانلود فایل اکسل پاسخ‌ها", 
                             data=current_data.to_csv().encode('utf-8-sig'), 
                             file_name="delphi_results.csv")

else:
    st.title("پرسشنامه آنلاین دلفی و AHP")
    # منطق ورود با ID و نمایش میانه (مطابق کد قبلی)
    expert_id = st.text_input("کد خبره خود را وارد کنید:")
    
    if expert_id:
        st.success(f"خوش آمدید خبره شماره {expert_id}")
        # در اینجا سوالات نمایش داده می‌شود و در پایان:
        if st.button("ذخیره موقت و ارسال"):
            # منطق ذخیره در فایل CSV برای بازیابی بعدی
            st.info("پاسخ‌های شما ذخیره شد. می‌توانید بعداً برگردید.")

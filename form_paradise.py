import streamlit as st
from datetime import datetime
import base64
import os

# ================== تنظیم بک‌گراند ==================

def set_background(image_file):
    with open(image_file, "rb") as f:
        data = f.read()
    encoded = base64.b64encode(data).decode()

    st.markdown(
        f"""
        <style>
        html, body, [data-testid="stApp"] {{
            background: url("data:image/jpeg;base64,{encoded}") no-repeat center center fixed;
            background-size: cover;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# 📌 اگر تصویرت PNG واقعی بود و پس‌زمینه نیومد، فقط این خط رو تغییر بده:
# background: url("data:image/jpeg;base64,{encoded}") → background: url("data:image/png;base64,{encoded}")

# اجرای بک‌گراند (تغییر نام فایل در صورت نیاز)
set_background("background.jpeg")


# ================== نمایش لوگو ==================

def show_logo():
    logo_path = "logo_paradise.png"
    if os.path.exists(logo_path):
        with open(logo_path, "rb") as f:
            logo_data = f.read()
        logo_base64 = base64.b64encode(logo_data).decode()
        st.markdown(
            f"""
            <div style='text-align:center; padding-top: 20px'>
                <img src='data:image/png;base64,{logo_base64}' width='150'>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.warning("⚠️ فایل لوگو پیدا نشد!")

show_logo()


# ================== عنوان‌ها ==================

st.markdown(
    "<h1 style='text-align:center; color:#FFD700; font-family:Vazir;'>پروژه پارادایس</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<h4 style='text-align:center; color:white;'>فرم رزرو بازدید از واحدهای لوکس</h4>",
    unsafe_allow_html=True
)


# ================== فرم ==================

with st.form("visit_form"):
    name = st.text_input("نام و نام خانوادگی")
    phone = st.text_input("شماره تماس")

    floor = st.selectbox("طبقه", [f"طبقه {i}" for i in range(0, 11)])
    unit = st.selectbox("واحد", [
        "یک غربی", "دو غربی", "سه غربی", "چهار غربی", "پنج غربی", "شش غربی", "هفت غربی", "هشت غربی",
        "دو میانی", "یک میانی",
        "یک شرقی", "دو شرقی", "سه شرقی", "چهار شرقی", "پنج شرقی", "شش شرقی", "هفت شرقی", "هشت شرقی"
    ])

    visit_date = st.date_input("تاریخ بازدید", datetime.today())
    visit_time = st.time_input("ساعت بازدید", datetime.now().time())

    submitted = st.form_submit_button("ثبت فرم بازدید")

    if submitted:
        st.success("✅ اطلاعات شما با موفقیت ثبت شد.")
        st.info(f"""
        👤 نام: {name}
        📞 شماره تماس: {phone}
        🏢 طبقه: {floor}
        🏠 واحد: {unit}
        📅 تاریخ: {visit_date}
        ⏰ ساعت: {visit_time}
        """)

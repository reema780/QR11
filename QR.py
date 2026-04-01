import streamlit as st
import pandas as pd
import qrcode
from io import BytesIO
from datetime import datetime

st.set_page_config(page_title="FlowMind Dashboard", layout="wide")

st.title("🌊 FlowMind - تسجيل وتحليل البيانات المتقدمة")

# ---------- فورم إدخال البيانات ----------
st.subheader("تسجيل طلب الخدمة")

with st.form("data_form"):
    student_id = st.text_input("الرقم الجامعي")
    service = st.selectbox("اختر الخدمة", ["خدمة 1", "خدمة 2", "خدمة 3"])
    category = st.selectbox("تصنيف الخدمة", ["تصنيف A", "تصنيف B", "تصنيف C"])
    submit_btn = st.form_submit_button("تسجيل")

if submit_btn:
    new_data = pd.DataFrame({
        "الرقم الجامعي": [student_id],
        "الخدمة": [service],
        "تصنيف": [category],
        "وقت_الوصول": [datetime.now()],
    })
    try:
        df = pd.read_csv("flowmind_data.csv")
        df['وقت_الوصول'] = pd.to_datetime(df['وقت_الوصول'])
        df = pd.concat([df, new_data], ignore_index=True)
    except FileNotFoundError:
        df = new_data
    df.to_csv("flowmind_data.csv", index=False)
    st.success("✅ تم تسجيل البيانات بنجاح!")

# ---------- عرض الداشبورد ----------
st.subheader("📊 الداشبورد التحليلي")

try:
    df = pd.read_csv("flowmind_data.csv")
    df['وقت_الوصول'] = pd.to_datetime(df['وقت_الوصول'])

    # الإحصائيات العامة
    st.markdown(f"**عدد الطلبات الإجمالي:** {len(df)}")
    
    # عدد الطلبات لكل خدمة
    st.markdown("**عدد الطلبات لكل خدمة:**")
    st.bar_chart(df['الخدمة'].value_counts())
    
    # عدد الطلبات لكل تصنيف
    st.markdown("**عدد الطلبات لكل تصنيف:**")
    st.bar_chart(df['تصنيف'].value_counts())
    
    # متوسط وقت الانتظار لكل خدمة (بافتراض كل خدمة تحتاج وقت معين ثابت أو محسوب)
    # هنا مجرد مثال: نفترض أن الانتظار = الفرق بين وقت الوصول والآن
    df['وقت_انتظار'] = (datetime.now() - df['وقت_الوصول']).dt.total_seconds()/60
    st.markdown("**متوسط وقت الانتظار لكل خدمة (بالدقائق):**")
    avg_wait = df.groupby('الخدمة')['وقت_انتظار'].mean()
    st.bar_chart(avg_wait)
    
    # جدول كامل للبيانات
    st.subheader("جدول البيانات الكامل")
    st.dataframe(df)
    
except FileNotFoundError:
    st.info("لا توجد بيانات بعد.")

# ---------- توليد QR Code للوصول للفورم ----------
st.subheader("QR Code للوصول للفورم")
url = "https://your-streamlit-app-link"  # ضع الرابط بعد رفع التطبيق
qr = qrcode.QRCode(version=1, box_size=10, border=5)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")

buffer = BytesIO()
img.save(buffer, format="PNG")
st.image(buffer, caption="امسح الباركود لتسجيل بياناتك")
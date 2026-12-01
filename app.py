import streamlit as st
from supabase import create_client

# --- 1. ربط Supabase - خلي مفاتيحك القديمة هنا ---
SUPABASE_URL = "https://eomipgcystqpfatohwbs.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImVvbWlwZ2N5c3RxcGZhdG9od2JzIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTU4MjM1NTgsImV4cCI6MjExMTM5OTU1OH0.0iTdcDL8wuNGs2w2QXbc52Z0mCE3xVhnK87jjCP7vcA"
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

st.set_page_config(page_title="الائتلاف السوداني للتعليم للجميع", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@600;800&display=swap');
* {font-family: 'Cairo', sans-serif; direction: rtl; color: black !important;}
.stApp {background-color: #8FE38F;}
h1, h2, h3, p, label, span {color: black !important;}
header {visibility: hidden;}
.bravo-header {
    background: #2E9E4F;
    border-radius: 0 0 25px 25px;
    padding: 20px 18px 35px 18px;
    color: black; margin: -70px -20px 0 -20px;
}
.bravo-header h1 {font-size: 22px !important; font-weight: 800; margin: 0; color: black !important;}
.bravo-header p {font-size: 14px; color: black !important; margin: 2px 0 0 0;}
.logo-img {
    width: 55px; height: 55px;
    border-radius: 50%;
    object-fit: cover;
    float: left;
    background: white;
}
.main-card {
    background: #8FE38F !important;
    border-radius: 20px; padding: 20px;
    margin-top: -20px; text-align: center;
    box-shadow: none !important;
}
.main-card h3, .main-card p {color: black !important;}
div.stButton > button {
    background: #2E9E4F !important; border: none !important; border-radius: 18px !important;
    height: 110px !important; font-size: 17px !important; font-weight: 700 !important; color: black !important;
}
.bottom-nav {
    position: fixed; bottom: 0; left: 0; right: 0; background: #8FE38F;
    display: flex; justify-content: space-around; padding: 12px 0;
    border-top: 1px solid #2E9E4F; font-size: 13px; color: black; text-align:center;
}
input {color: black !important; background: white !important;}
</style>
""", unsafe_allow_html=True)

# --- 2. تسجيل الدخول - نفس القديم ---
if "user" not in st.session_state:
    st.session_state.user = None

if st.session_state.user is None:
    st.markdown("<h1 style='text-align:center;'>الائتلاف السوداني للتعليم للجميع</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;'>منتدى الباحثين</p>", unsafe_allow_html=True)
    username = st.text_input("اسم المستخدم")
    password = st.text_input("كلمة السر", type="password")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("دخول"):
            res = supabase.table("users").select("*").eq("username", username).eq("password", password).execute()
            if res.data:
                st.session_state.user = username
                st.rerun()
            else:
                st.error("الاسم أو كلمة السر غلط")
    with c2:
        if st.button("حساب جديد"):
            supabase.table("users").insert({"username": username, "password": password}).execute()
            st.success("تم التسجيل، ادخل هسي")
    st.stop()

# --- 3. الهيدر بتاع برافو ---
user = st.session_state.user
st.markdown(f"""
<div class="bravo-header">
    <img class="logo-img" src="https://raw.githubusercontent.com/aligolit-code/itilaf/main/icon-512.png">
    <h1>الائتلاف السوداني للتعليم للجميع</h1>
    <p>منتدى الباحثين</p>
    <p style="font-size:13px; margin-top:8px;">أهلاً، {user} 👋</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-card">
    <h3 style="margin:0; font-size:18px;">مرحب بيك في منتدى الباحثين 🎓</h3>
    <p style="color:#777; font-size:14px; margin:5px 0 0 0;">شارك بحثك، وناقش، وتواصل مع الأعضاء</p>
</div>
""", unsafe_allow_html=True)

st.write("### خدماتك")
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("👤\nالصفحة\nالشخصية"):
        st.session_state.page = "profile"
with col2:
    if st.button("👥\nالأعضاء"):
        st.session_state.page = "members"
with col3:
    if st.button("💬\nغرفة\nالنقاش"):
        st.session_state.page = "chat"

page = st.session_state.get("page", "home")

# --- 4. الصفحة الشخصية - مربوطة بـ users ---
if page == "profile":
    st.markdown("## 👤 الصفحة الشخصية")
    res = supabase.table("users").select("*").eq("username", user).execute()
    if res.data:
        st.write(f"**الاسم:** {res.data[0].get('username')}")
        st.write(f"**رقم العضو:** {res.data[0].get('id')}")
    bio = st.text_input("نبذة عني", placeholder="اكتب نبذة عن بحثك...")
    if st.button("حفظ الملف"):
        st.success("تم حفظ ملفك ✅")

# --- 5. الأعضاء - مربوطة بـ users ---
elif page == "members":
    st.markdown("## 👥 الأعضاء")
    res = supabase.table("users").select("*").execute()
    for m in res.data:
        st.markdown(f"""
        <div style="background:white; padding:12px; border-radius:15px; margin-bottom:8px;">
            👤 <b>{m.get('username')}</b> - عضو رقم {m.get('id')}
        </div>
        """, unsafe_allow_html=True)

# --- 6. غرفة النقاش - مربوطة بـ messages ---
elif page == "chat":
    st.markdown("## 💬 غرفة النقاش")
    new_msg = st.text_input("اكتب رسالتك هنا...")
    if st.button("إرسال"):
        if new_msg:
            supabase.table("messages").insert({"sender": user, "content": new_msg}).execute()
            st.rerun()
    res = supabase.table("messages").select("*").order("id", desc=True).execute()
    for m in res.data:
        st.markdown(f"""
        <div style="background:white; padding:12px; border-radius:15px; margin-bottom:8px;">
            <b>{m.get('sender')}:</b><br>{m.get('content')}
        </div>
        """, unsafe_allow_html=True)

if st.button("تسجيل خروج"):
    st.session_state.user = None
    st.rerun()

st.markdown("""
<div class="bottom-nav">
    <div>🏠<br>الرئيسية</div>
    <div>👥<br>الأعضاء</div>
    <div>💬<br>النقاش</div>
    <div>👤<br>حسابي</div>
</div>
""", unsafe_allow_html=True)

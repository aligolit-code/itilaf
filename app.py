import streamlit as st
from supabase import create_client
import base64

# --- الاتصال ---
URL = "ضع رابط Supabase هنا"
KEY = "ضع المفتاح هنا"
supabase = create_client(URL, KEY)

st.set_page_config(page_title="الائتلاف السوداني للتعليم للجميع", layout="wide")

# --- القائمة الجانبية ---
st.sidebar.title("الائتلاف السوداني للتعليم للجميع")
st.sidebar.write("منتدى الباحثين")

st.write("### رقم الواتساب بتاعي")
wa = st.text_input value=user.get("whatsapp_number") or "")
if st.button("حفظ رقم الواتساب"):
    supabase.table("itilaf_users").update({"whatsapp_number": wa}).eq("username", user['username']).execute()
    st.success("تم حفظ رقمك!")
    st.rerun()

if user.get("whatsapp_number"):
    st.link_button("💬 راسلني واتساب", f"https://wa.me/{user['whatsapp_number']}")



page = st.sidebar.radio("اذهب إلى:", ["غرفة النقاش العامة", "الملف الشخصي"])

# --- تسجيل الدخول ---
if "user" not in st.session_state:
    st.session_state.user = None

if not st.session_state.user:
    st.title("تسجيل الدخول")
    username = st.text_input("اسم المستخدم")
    password = st.text_input("كلمة السر", type="password")
    c1, c2 = st.columns(2)
    if c1.button("دخول"):
        res = supabase.table("itilaf_users").select("*").eq("username", username).eq("password", password).execute()
        if res.data:
            st.session_state.user = res.data[0]
            st.rerun()
        else:
            st.error("اسم المستخدم أو كلمة السر غلط")
    if c2.button("حساب جديد"):
        supabase.table("itilaf_users").insert({"username": username, "password": password}).execute()
        st.success("تم إنشاء حسابك، دوس دخول هسي")
    st.stop()

user = st.session_state.user
st.sidebar.write(f"مرحباً: {user['username']}")
if st.sidebar.button("تسجيل خروج"):
    st.session_state.user = None
    st.rerun()

# --- 1. غرفة النقاش ---
if page == "غرفة النقاش العامة":
    st.title("غرفة النقاش العامة")
    msgs = supabase.table("itilaf_messages").select("*").order("created_at").execute()
    for m in msgs.data:
        st.write(f"**{m['username']}:** {m['message']}")
    new_msg = st.text_input("اكتب رسالتك...")
    if st.button("إرسال"):
        supabase.table("itilaf_messages").insert({"username": user['username'], "message": new_msg}).execute()
        st.rerun()

# --- 2. الملف الشخصي + رفع الصورة ---
elif page == "الملف الشخصي":
    st.title("الملف الشخصي")
    st.write(f"**الاسم:** {user['username']}")
    
    # عرض الصورة لو موجودة
    if user.get("profile_pic"):
        st.image(user["profile_pic"], width=200)
    
    st.write("### رفع الصورة الشخصية")
    uploaded = st.file_uploader("اختار صورتك", type=["jpg","png","jpeg"])
    if uploaded and st.button("حفظ الصورة"):
        # تحويل الصورة لنص وحفظها
        b64 = base64.b64encode(uploaded.read()).decode()
        img_url = f"data:image/jpeg;base64,{b64}"
        supabase.table("itilaf_users").update({"profile_pic": img_url}).eq("username", user['username']).execute()
        st.success("تم حفظ صورتك!")
        st.rerun()

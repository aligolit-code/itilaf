import streamlit as st
from supabase import create_client

SUPABASE_URL = "https://eomipgcystqpfatohwbs.supabase.co"
SUPABASE_KEY = "sb_publishable_7l3LQ7uBwxdfSnuoEMxyUA_Wbx3x1r6"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

st.set_page_config(page_title="الائتلاف السوداني للتعليم للجميع", layout="wide")

st.markdown("<h1 style='text-align:center; font-size:50px;'>الائتلاف السوداني للتعليم للجميع</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; font-size:18px; color:grey;'>منتدي الباحثين</p>", unsafe_allow_html=True)

if "user" not in st.session_state:
    st.session_state.user = None

if not st.session_state.user:
    st.subheader("سجل دخول / حساب جديد")
    st.caption("التسجيل مباشر من غير موافقة")
    username = st.text_input("اسم المستخدم")
    password = st.text_input("كلمة السر", type="password")
    c1, c2 = st.columns(2)
    if c1.button("دخول"):
        res = supabase.table("users").select("*").eq("username", username).eq("password", password).execute()
        if res.data:
            st.session_state.user = res.data[0]
            st.rerun()
        else:
            st.error("اسم المستخدم او كلمة السر غلط")
    if c2.button("حساب جديد"):
        if username and password:
            try:
                supabase.table("users").insert({"username": username, "password": password}).execute()
                st.success("اتعمل الحساب، اعمل دخول هسي")
            except:
                st.error("الاسم ده مستخدم قبل كده")
    st.stop()

user = st.session_state.user
st.success(f"مرحب بيك يا {user['username']} 👋")
if st.button("تسجيل خروج"):
    st.session_state.user = None
    st.rerun()

tab1, tab2, tab3 = st.tabs(["👥 الأعضاء", "💬 غرفة الدردشة", "📁 ملفي"])

with tab1:
    st.subheader("أعضاء الائتلاف")
    members = supabase.table("users").select("*").order("id", desc=True).execute().data
    for m in members:
        with st.container(border=True):
            st.write(f"**{m.get('full_name') or m.get('username','')}**")
            st.write(f"@{m.get('username','')}")
            if m.get("field"):
                st.write(f"التخصص: {m.get('field')}")
            if m.get("bio"):
                st.write(m.get("bio"))

with tab2:
    st.subheader("غرفة دردشة الباحثين")
    msgs = supabase.table("messages").select("*").order("id", desc=True).execute().data
    for msg in msgs:
        with st.container(border=True):
            st.write(f"**{msg.get('sender','')}**: {msg.get('content','')}")
    st.divider()
    with st.form("chat_form"):
        content = st.text_area("اكتب رسالتك...")
        if st.form_submit_button("إرسال"):
            if content.strip():
                supabase.table("messages").insert({"sender": user['username'], "content": content}).execute()
                st.rerun()

with tab3:
    st.subheader("ملفي الشخصي")
    full_name = st.text_input("الاسم الكامل", value=user.get("full_name") or "")
    field = st.text_input("التخصص / مجال البحث", value=user.get("field") or "")
    bio = st.text_area("نبذة عني", value=user.get("bio") or "")
    if st.button("حفظ ملفي"):
        supabase.table("users").update({"full_name": full_name, "field": field, "bio": bio}).eq("id", user["id"]).execute()
        st.success("اتحفظ ملفك!")
        st.rerun()

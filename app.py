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
    st.caption("التسجيل مباشر من غير موافقة، سجل وادخل طوالي")
    username = st.text_input("اسم المستخدم")
    password = st.text_input("كلمة السر", type="password")
    c1, c2 = st.columns(2)
    if c1.button("دخول"):
        res = supabase.table("itilaf_users").select("*").eq("username", username).eq("password", password).execute()
        if res.data:
            st.session_state.user = res.data[0]
            st.rerun()
        else:
            st.error("اسم المستخدم او كلمة السر غلط")
    if c2.button("حساب جديد"):
        if username and password:
            try:
                supabase.table("itilaf_users").insert({"username": username, "password": password, "name": username}).execute()
                st.success("اتعمل الحساب، اعمل دخول هسي - من غير موافقة")
            except Exception as e:
                st.error(f"الاسم ده مستخدم قبل كده")
    st.stop()

user = st.session_state.user
st.success(f"مرحب بيك يا {user['username']} 👋")
if st.button("تسجيل خروج"):
    st.session_state.user = None
    st.rerun()

tab1, tab2, tab3 = st.tabs(["👥 الأعضاء", "💬 غرفة الدردشة", "📁 ملفي"])

with tab1:
    st.subheader("أعضاء الائتلاف")
    members = supabase.table("itilaf_users").select("*").order("id", desc=True).execute().data
    for m in members:
        with st.container(border=True):
            st.write(f"**{m.get('name') or m.get('username','')}**")
            st.write(f"@{m.get('username','')}")
            st.caption(f"رقم العضو: {m.get('id','')}")

with tab2:
    st.subheader("غرفة دردشة الباحثين")
    st.caption("كل الأعضاء شايفين الرسائل هنا، اكتب وارسل طوالي")
    msgs = supabase.table("itilaf_messages").select("*").order("id", desc=True).execute().data
    for msg in msgs:
        with st.container(border=True):
            st.write(f"**{msg.get('name') or msg.get('username','')}**: {msg.get('text','')}")
    st.divider()
    with st.form("chat_form"):
        content = st.text_area("اكتب رسالتك...")
        c1, c2 = st.columns([1, 4])
        if c1.form_submit_button("إرسال"):
            if content.strip():
                supabase.table("itilaf_messages").insert({"name": user.get('name') or user['username'], "username": user['username'], "text": content}).execute()
                st.rerun()
        if c2.form_submit_button("تحديث 🔄"):
            st.rerun()

with tab3:
    st.subheader("ملفي الشخصي")
    st.write(f"اسم المستخدم: **{user['username']}**")
    full_name = st.text_input("الاسم الكامل", value=user.get("name") or "")
    if st.button("حفظ ملفي"):
        supabase.table("itilaf_users").update({"name": full_name}).eq("id", user["id"]).execute()
        st.success("اتحفظ ملفك!")
        st.rerun()

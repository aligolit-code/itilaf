import streamlit as st
from supabase import create_client

SUPABASE_URL = "https://eomipgcystqpfatohwbs.supabase.co"
SUPABASE_KEY = "sb_publishable_7l3LQ7uBwxdfSnuoEMxyUA_Wbx3x1r6"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

st.markdown("<h1 style='text-align: center;'>الائتلاف السوداني للتعليم للجميع</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 18px;'>منتدى الباحثين</p>", unsafe_allow_html=True)

# --- القائمة الجانبية ---
if "user" in st.session_state and st.session_state.user:
    st.sidebar.title(f"أهلا {st.session_state.user}")
    menu = st.sidebar.radio("القائمة", ["🏠 غرفة النقاش العامة", "👥 الأعضاء", "👤 صفحتي"])
    if st.sidebar.button("🚪 تسجيل خروج"):
        st.session_state.user = None
        st.rerun()
else:
    menu = "دخول"

# --- شاشة الدخول ---
if menu == "دخول":
    st.markdown("<h1 style='text-align:center;'>إتلاف - للتعليم للجميع</h1>", unsafe_allow_html=True)
    st.subheader("سجل حساب جديد / دخول")
    st.caption("من غير موافقة، سجل وادخل طوالي")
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
        supabase.table("itilaf_users").insert({"username": username, "password": password}).execute()
        st.success("تم إنشاء حسابك، دوس دخول هسي")
    st.stop()

# --- غرفة النقاش ---
if menu == "🏠 غرفة النقاش العامة":
    st.title("غرفة النقاش العامة")
    msgs = supabase.table("itilaf_messages").select("*").order("id", desc=True).limit(30).execute().data
    for m in msgs:
        st.write(f"**{m.get('username','')}**: {m.get('message','')}")
    msg = st.text_input("اكتب رسالتك...")
    if st.button("إرسال"):
        if msg:
            supabase.table("itilaf_messages").insert({"username": st.session_state.user['username'], "message": msg}).execute()
            st.rerun()

# --- الأعضاء ---
elif menu == "👥 الأعضاء":
    st.title("الأعضاء")
    users = supabase.table("itilaf_users").select("*").execute().data
    for u in users:
        col1, col2 = st.columns([1, 4])
        with col1:
            if u.get('photo_url'):
                st.image(u['photo_url'], width=60)
            else:
                st.write("👤")
        with col2:
            st.write(f"**{u['username']}** - {u.get('bio') or ''}")
            if u.get('whatsapp'):
                st.link_button(f"واتساب {u['username']}", f"https://wa.me/{u['whatsapp']}")

# --- صفحتي ---
elif menu == "👤 صفحتي":
    st.title("صفحتي - تعديل ملفي")
    me = supabase.table("itilaf_users").select("*").eq("username", st.session_state.user['username']).execute().data[0]
    if me.get('photo_url'):
        st.image(me['photo_url'], width=120)
    photo = st.text_input("رابط صورتك", value=me.get('photo_url') or "")
    wa = st.text_input("رقم الواتساب (مثال 249910000000)", value=me.get('whatsapp') or "")
    bio = st.text_area("نبذة عنك", value=me.get('bio') or "")
    if st.button("حفظ ملفي"):
        supabase.table("itilaf_users").update({"photo_url": photo, "whatsapp": wa, "bio": bio}).eq("username", st.session_state.user['username']).execute()
        st.success("تم حفظ ملفك")
        st.rerun()

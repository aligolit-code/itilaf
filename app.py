import streamlit as st
from supabase import create_client

SUPABASE_URL = "https://eomipgcystqpfatohwbs.supabase.co"
SUPABASE_KEY = "sb_publishable_7l3LQ7uBwxdfSnuoEMxyUA_Wbx3x1r6"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

st.set_page_config(page_title="SUDAN MARKET", layout="wide")
st.title("🇸🇩 SUDAN MARKET")

# --- تسجيل دخول بسيط ---
if "user" not in st.session_state:
    st.session_state.user = None

if not st.session_state.user:
    st.subheader("سجل دخول")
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

# --- اضافة منتج ---
st.subheader("أضف منتج")
with st.form("add"):
    name = st.text_input("اسم المنتج")
    price = st.number_input("السعر", min_value=0)
    desc = st.text_area("الوصف")
    img = st.text_input("رابط صورة (اختياري)")
    if st.form_submit_button("نشر"):
        supabase.table("products").insert({"name": name, "price": price, "description": desc, "image_url": img, "owner": user['username']}).execute()
        st.success("اتنشر!")
        st.rerun()

# --- عرض المنتجات ---
st.subheader("المنتجات")
prods = supabase.table("products").select("*").order("id", desc=True).execute().data
for p in prods:
    with st.container(border=True):
        if p.get("image_url"):
            st.image(p["image_url"], width=200)
        st.write(f"**{p['name']}** - {p['price']} جنيه")
        st.write(p.get("description",""))
        st.caption(f"من: {p.get('owner','')}")

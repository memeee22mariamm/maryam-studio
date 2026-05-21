import streamlit as st

# إعدادات الصفحة (الاسم والأيقونة)
st.set_page_config(page_title="Maryam's Studio", page_icon="🎀")

# تصميم وردي وكيوت للواجهة باستخدام CSS
st.markdown("""
    <style>
    .main {
        background-color: #FFF0F5;
    }
    .stButton>button {
        background-color: #FFB6C1;
        color: white;
        border-radius: 20px;
        border: none;
        padding: 10px 20px;
    }
    h1 {
        color: #FF69B4;
        text-align: center;
        font-family: 'Comic Sans MS', cursive, sans-serif;
    }
    .stTextInput>div>div>input {
        border: 2px solid #FFB6C1;
    }
    </style>
    """, unsafe_allow_html=True)

# عنوان التطبيق
st.title("🎀 Maryam's Studio 🎀")
st.subheader("أهلاً بكِ مريم في استديو الإبداع الخاص بكِ!")

# مكان المحادثة مع الصديق المساعد
user_input = st.text_input("وش الفكرة اللي في راسك اليوم؟ (لعبة، تطبيق، رسمة...)", placeholder="اكتبي هنا...")

if user_input:
    st.write(f"✨ صديقك المساعد يفكر الآن في فكرتك الرهيبة: **{user_input}**")
    st.info("قريباً بنفعل خاصية الناقد الفني والمكالمات الصوتية!")

# أزرار سريعة
col1, col2 = st.columns(2)
with col1:
    if st.button("توليد صورة للفكرة 🎨"):
        st.write("جاري تجهيز الألوان والفرشاة...")

with col2:
    if st.button("تحليل القصة 📖"):
        st.write("جاري حبك أحداث القصة الحماسية...")
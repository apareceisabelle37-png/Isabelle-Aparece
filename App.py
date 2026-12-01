
import streamlit as st
from pathlib import Path

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Isabelle L. Aparece | My Profile",
    page_icon="",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>
    .stApp {
        background-color: #0e0e0e;
        color: white;
    }

    h1, h2, h3 {
        color: #ff69b4 !important;
    }

    .main-title {
        font-size: 42px;
        font-weight: bold;
        color: #ff69b4;
        margin-bottom: 5px;
    }

    .subtitle {
        font-size: 19px;
        color: #dddddd;
    }

    .profile-card {
        background-color: #1c1c1c;
        padding: 25px;
        border-radius: 15px;
        border: 1px solid #ff69b4;
        margin-bottom: 20px;
    }

    .hobby {
        background-color: #292929;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        border: 1px solid #ff69b4;
    }

    .pink-text {
        color: #ff69b4;
        font-weight: bold;
    }

    footer {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown(
    '<div class="main-title">WELCOME TO MY PROFILE!</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Get to know more about me and my interests.</div>',
    unsafe_allow_html=True
)

st.write("")
st.markdown("---")

# PROFILE SECTION
col1, col2 = st.columns([1, 2])

with col1:
    image_path = Path(__file__).parent / "Isabelle.jpg"

    if image_path.exists():
        st.image(str(image_path), width=280)
    else:
        st.warning("Please upload Isabelle.webp to your repository.")

with col2:
    st.markdown(
        '<div class="main-title">Isabelle L. Aparece</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Mechanical Engineering Student</div>',
        unsafe_allow_html=True
    )

    st.write("")
    st.markdown("""
    Hello! I am Isabelle L. Aparece, a second-year
    Bachelor of Science in Mechanical Engineering student.

    I am passionate about learning new things, exploring
    my interests, and improving my skills. I enjoy balancing
    my academic journey with activities that allow me to
    express myself and stay active.
    """)

st.write("")
st.markdown("---")

# ABOUT ME
st.markdown("## ABOUT ME")

st.markdown("""
<div class="profile-card">
    <p><span class="pink-text">Name:</span> Isabelle L. Aparece</p>
    <p><span class="pink-text">Course:</span> Bachelor of Science in Mechanical Engineering</p>
    <p><span class="pink-text">Year Level:</span> 2nd Year College</p>
    <p><span class="pink-text">Field:</span> Engineering</p>
</div>
""", unsafe_allow_html=True)

# HOBBIES
st.markdown("## MY HOBBIES")
st.write("Here are some of the activities I enjoy doing during my free time.")

h1, h2, h3 = st.columns(3)

with h1:
    st.markdown("""
    <div class="hobby">
        <h3>VOLLEYBALL</h3>
        <p>I enjoy playing volleyball,
        staying active, and developing teamwork.</p>
    </div>
    """, unsafe_allow_html=True)

with h2:
    st.markdown("""
    <div class="hobby">
        <h3>SINGING</h3>
        <p>Singing allows me to express myself
        and enjoy music.</p>
    </div>
    """, unsafe_allow_html=True)

with h3:
    st.markdown("""
    <div class="hobby">
        <h3>DANCING</h3>
        <p>I love dancing because it lets me
        express my creativity and energy.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.markdown("---")

# FOOTER
st.markdown("""
<div style="text-align:center; padding:20px;">
    <p style="color:#ff69b4; font-size:18px;">
        Thank you for visiting my profile!
    </p>
    <p style="color:#aaaaaa;">
        © 2026 Isabelle L. Aparece | Personal Profile
    </p>
</div>
""", unsafe_allow_html=True)

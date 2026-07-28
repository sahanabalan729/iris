import streamlit as st
import sqlite3
import hashlib
from pathlib import Path

st.set_page_config(
    page_title="Iris Flower Prediction",
    page_icon="🌸",
    layout="centered"
)

# Load CSS
css_path = Path(__file__).parent.parent / "styles" / "style.css"

with open(css_path) as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------- Database ---------------- #

conn = sqlite3.connect("users.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    email TEXT,
    password TEXT
)
""")

conn.commit()

# ---------------- Password Hash ---------------- #

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ---------------- Session ---------------- #

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- Login UI ---------------- #

st.markdown("<h1>🌸 Iris Flower Species Prediction</h1>", unsafe_allow_html=True)

st.markdown("<h2 style='text-align:center;'>Welcome Back</h2>", unsafe_allow_html=True)

st.markdown(
    "<p style='text-align:center;'>Login to continue predicting Iris flower species.</p>",
    unsafe_allow_html=True
)

st.markdown("---")

username = st.text_input(
    "👤 Username",
    placeholder="Enter your username"
)

password = st.text_input(
    "🔒 Password",
    type="password",
    placeholder="Enter your password"
)

st.write("")

if st.button("🔓 Login"):

    if username.strip() == "" or password.strip() == "":
        st.error("Please enter username and password.")

    else:

        hashed_password = hash_password(password)

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, hashed_password)
        )

        user = cursor.fetchone()

        if user:

            st.session_state.logged_in = True
            st.session_state.username = username

            st.success("✅ Login Successful!")

            st.balloons()

            st.rerun()

        else:

            st.error("❌ Invalid Username or Password.")

st.write("")

st.markdown(
    "<center><b>Don't have an account?</b></center>",
    unsafe_allow_html=True
)

st.write("")

if st.button("📝 Create Account"):
    st.switch_page("pages/Register.py")
import streamlit as st
import sqlite3
import hashlib
from pathlib import Path

st.set_page_config(
    page_title="Register",
    page_icon="📝",
    layout="centered"
)

# ---------- Load CSS ----------
css_path = Path(__file__).parent.parent / "styles" / "style.css"

with open(css_path) as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------- Database ----------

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


# ---------- Password Hash ----------

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# ---------- Register UI ----------

st.markdown("<h1>📝 Create Account</h1>", unsafe_allow_html=True)

st.markdown(
    "<p style='text-align:center;'>Create your account to start predicting Iris flower species.</p>",
    unsafe_allow_html=True
)

st.markdown("---")

username = st.text_input(
    "👤 Username",
    placeholder="Enter username"
)

email = st.text_input(
    "📧 Email",
    placeholder="Enter email"
)

password = st.text_input(
    "🔒 Password",
    type="password",
    placeholder="Enter password"
)

confirm_password = st.text_input(
    "🔐 Confirm Password",
    type="password",
    placeholder="Confirm password"
)

st.write("")

if st.button("📝 Register"):

    if username.strip() == "" or email.strip() == "" or password.strip() == "" or confirm_password.strip() == "":
        st.error("Please fill all the fields.")

    elif password != confirm_password:
        st.error("Passwords do not match.")

    else:

        cursor.execute(
            "SELECT * FROM users WHERE username=?",
            (username,)
        )

        existing_user = cursor.fetchone()

        if existing_user:

            st.error("Username already exists.")

        else:

            hashed_password = hash_password(password)

            cursor.execute(
                "INSERT INTO users(username,email,password) VALUES(?,?,?)",
                (
                    username,
                    email,
                    hashed_password
                )
            )

            conn.commit()

            st.success("🎉 Registration Successful!")

            st.balloons()

            st.info("You can now login using your credentials.")

st.write("")

st.markdown(
    "<center><b>Already have an account?</b></center>",
    unsafe_allow_html=True
)

st.write("")

if st.button("🔑 Back to Login"):
    st.switch_page("pages/Login.py")
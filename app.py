import streamlit as st

st.set_page_config(
    page_title="Iris Flower Prediction",
    page_icon="🌸",
    layout="centered"
)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

login_page = st.Page(
    "pages/Login.py",
    title="Login",
    icon="🔐"
)

register_page = st.Page(
    "pages/register.py",
    title="Register",
    icon="📝"
)

prediction_page = st.Page(
    "pages/Prediction.py",
    title="Prediction",
    icon="🌸"
)

if st.session_state.logged_in:
    pg = st.navigation(
        {
            "Application": [prediction_page]
        }
    )
else:
    pg = st.navigation(
        {
            "Authentication": [
                login_page,
                register_page
            ]
        }
    )

pg.run()
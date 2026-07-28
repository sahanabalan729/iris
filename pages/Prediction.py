import streamlit as st
import pandas as pd
import pickle
import os
from pathlib import Path
from PIL import Image

# ---------- Load CSS ----------
css_path = Path(__file__).parent.parent / "styles" / "style.css"

with open(css_path) as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Login Check
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first.")
    st.stop()

# Sidebar
with st.sidebar:
    st.write(f"👋 Welcome, {st.session_state.username}")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.switch_page("Login.py")

# Load Model
with open("logistic_regression.pkl", "rb") as file:
    lr_model = pickle.load(file)

species_avg = {
    "Iris-setosa": [5.0, 3.4, 1.5, 0.2],
    "Iris-versicolor": [5.9, 2.8, 4.3, 1.3],
    "Iris-virginica": [6.6, 3.0, 5.6, 2.0]
}
# Image folder

# Image folder
image_dir = Path(__file__).parent.parent / "images"

flower_images = {
    "Iris-setosa": image_dir / "setosa.jfif",
    "Iris-versicolor": image_dir / "versicolor.jfif",
    "Iris-virginica": image_dir / "virginica.jfif"
}

st.title("🌸 Iris Flower Species Prediction")
st.write("Enter the flower measurements below.")

# Two-column layout
col1, col2 = st.columns(2)

with col1:
    sepal_length = st.number_input(
        "Sepal Length (cm)",
        min_value=0.0,
        value=5.1
    )

    petal_length = st.number_input(
        "Petal Length (cm)",
        min_value=0.0,
        value=1.4
    )

with col2:
    sepal_width = st.number_input(
        "Sepal Width (cm)",
        min_value=0.0,
        value=3.5
    )

    petal_width = st.number_input(
        "Petal Width (cm)",
        min_value=0.0,
        value=0.2
    )

if st.button("Predict"):

    if not (4.3 <= sepal_length <= 7.9):
        st.error("❌ Sepal Length must be between 4.3 and 7.9 cm.")

    elif not (2.0 <= sepal_width <= 4.4):
        st.error("❌ Sepal Width must be between 2.0 and 4.4 cm.")

    elif not (1.0 <= petal_length <= 6.9):
        st.error("❌ Petal Length must be between 1.0 and 6.9 cm.")

    elif not (0.1 <= petal_width <= 2.5):
        st.error("❌ Petal Width must be between 0.1 and 2.5 cm.")

    else:

        user_input = pd.DataFrame(
        [[
            sepal_length,
            sepal_width,
            petal_length,
            petal_width
        ]],
        columns=[
            "SepalLengthCm",
            "SepalWidthCm",
            "PetalLengthCm",
            "PetalWidthCm"
        ]
    )

    prediction = lr_model.predict(user_input)[0]  

    # ==========================
    # Confidence Score
    # ==========================
    probabilities = lr_model.predict_proba(user_input)[0]
    confidence = max(probabilities) * 100

    # Display Prediction
    st.success(f"🌸 Predicted Species: **{prediction}**")

    st.write(f"🎯 Confidence: **{confidence:.2f}%**")
    st.progress(int(confidence))

    # ==========================
    # Flower Image
    # ==========================
  

   
    img = Image.open(flower_images[prediction])
    st.image(img, caption=prediction, width=280)

    # ==========================
    # Download Prediction
    # ==========================
    result = pd.DataFrame({
        "Species": [prediction],
        "Confidence (%)": [round(confidence, 2)],
        "Sepal Length": [sepal_length],
        "Sepal Width": [sepal_width],
        "Petal Length": [petal_length],
        "Petal Width": [petal_width]
    })

    st.download_button(
        label="📥 Download Prediction",
        data=result.to_csv(index=False),
        file_name="iris_prediction.csv",
        mime="text/csv"
    )

    # ==========================
    # Comparison Chart
    # ==========================
    avg = species_avg[prediction]

    chart_df = pd.DataFrame({
        "Feature": [
            "Sepal Length",
            "Sepal Width",
            "Petal Length",
            "Petal Width"
        ],
        "Your Input": [
            sepal_length,
            sepal_width,
            petal_length,
            petal_width
        ],
        "Species Average": avg
    }).set_index("Feature")

    st.subheader("📊 Comparison with Predicted Species Average")
    st.bar_chart(chart_df)

    # ==========================
    # Recommendation
    # ==========================
    st.subheader("💡 Recommendation")

    if prediction == "Iris-setosa":
        st.info("""
🌱 Iris-setosa grows best in cool to moderate climates with well-drained soil.

• Water regularly but avoid overwatering.
• Prefers full sunlight or partial shade.
• Suitable for small gardens.
""")

    elif prediction == "Iris-versicolor":
        st.info("""
🌿 Iris-versicolor prefers moist soil and grows well near ponds or wetlands.

• Keep the soil consistently moist.
• Requires partial to full sunlight.
• Thrives in humid conditions.
""")

    else:
        st.info("""
🌸 Iris-virginica grows best in fertile, moist soil with full sunlight.

• Water regularly.
• Requires nutrient-rich soil.
• Best suited for spacious gardens.
""")
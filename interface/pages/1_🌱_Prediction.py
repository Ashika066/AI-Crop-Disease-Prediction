import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# Background Styling
bg_img = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1589254065878-42c9da997008?q=80&w=2670&auto=format&fit=crop&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
}
[data-testid="stHeader"] { background-color: rgba(0, 0, 0, 0); }
[data-testid="stToolbar"] { visibility: hidden; }
</style>
"""
st.markdown(bg_img, unsafe_allow_html=True)

st.title("🌱Prediction System")

class_name = [
    "Apple - Apple Scab", "Apple - Black Rot", "Apple - Cedar Apple Rust", "Apple - Healthy",
    "Blueberry - Healthy", "Cherry (including sour) - Powdery Mildew", "Cherry (including sour) - Healthy",
    "Corn (maize) - Cercospora Leaf Spot / Gray Leaf Spot", "Corn (maize) - Common Rust",
    "Corn (maize) - Northern Leaf Blight", "Corn (maize) - Healthy", "Grape - Black Rot",
    "Grape - Esca (Black Measles)", "Grape - Leaf Blight (Isariopsis Leaf Spot)", "Grape - Healthy",
    "Orange - Haunglongbing (Citrus Greening)", "Peach - Bacterial Spot", "Peach - Healthy",
    "Pepper, bell - Bacterial Spot", "Pepper, bell - Healthy", "Potato - Early Blight", "Potato - Late Blight",
    "Potato - Healthy", "Raspberry - Healthy", "Soybean - Healthy", "Squash - Powdery Mildew",
    "Strawberry - Leaf Scorch", "Strawberry - Healthy", "Tomato - Bacterial Spot", "Tomato - Early Blight",
    "Tomato - Late Blight", "Tomato - Leaf Mold", "Tomato - Septoria Leaf Spot",
    "Tomato - Spider Mites / Two-Spotted Spider Mite", "Tomato - Target Spot",
    "Tomato - Tomato Yellow Leaf Curl Virus", "Tomato - Tomato Mosaic Virus", "Tomato - Healthy"
]

@st.cache_resource
def load_model():
    return tf.keras.models.load_model("trained_plant_disease_model.h5")

model = load_model()

def model_prediction(image_file):
    image = Image.open(image_file).convert("RGB").resize((128, 128))
    input_arr = tf.keras.preprocessing.image.img_to_array(image)
    input_arr = np.expand_dims(input_arr, axis=0)
    prediction = model.predict(input_arr)
    return np.argmax(prediction), np.max(prediction)

st.code("Upload a clear image of a plant leaf...")

uploaded_file = st.file_uploader("Upload a plant leaf image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    st.image(uploaded_file, caption="Uploaded Image", width=300)

    if st.button("Predict"):
        with st.spinner("Analyzing..."):
            index, confidence = model_prediction(uploaded_file)
            st.success(f"🧠 Prediction: **{class_name[index]}**")
            st.info(f"📈 Confidence: **{confidence * 100:.2f}%**")
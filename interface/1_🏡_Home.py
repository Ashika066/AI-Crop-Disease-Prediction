import streamlit as st

st.set_page_config(page_title="Plant Disease Recognition", layout="wide")

# Background Styling
bg_img = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1563207153-f403bf289096?q=80&w=2671&auto=format&fit=crop&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
}
[data-testid="stHeader"] { background-color: rgba(0, 0, 0, 0); }
[data-testid="stToolbar"] { visibility: hidden; }
</style>
"""
st.markdown(bg_img, unsafe_allow_html=True)

st.title("🌿 Plant Disease Recognition System")

st.markdown("## 🌱 Project Information")

st.markdown("### 📌 Overview")
st.write("""
The **Plant Disease Recognition System** is a deep learning-based solution developed to assist farmers, researchers, and agriculturalists in detecting plant diseases early using just leaf images. By uploading a photo of a plant leaf, the system identifies whether it's healthy or affected by a specific disease, enabling timely action to prevent crop loss.
""")

st.markdown("### 🌾 Dataset Details")
st.write("""
The model is trained on the **[New Plant Diseases Dataset](https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset)** from Kaggle, which includes:
- **Total Images**: 87,000+
- **Image Type**: RGB (Color)
- **Categories**: 38 plant disease and healthy leaf classes
- **Data Split**:
    - **Training Set**: 70,295 images
    - **Validation Set**: 17,572 images
    - **Test Set**: 33 images (used for final predictions)
- **Image Size**: All images are resized to **128x128 pixels** before feeding into the model.
- The dataset was created using **offline augmentation** techniques to increase diversity and robustness.
""")

st.markdown("### 🎯 Project Goal")
st.write("""
The main objective of this project is to provide a fast, accurate, and user-friendly plant disease detection tool that:
- Helps in early identification of diseases
- Supports 38 different plant disease classes
- Is accessible via a simple web interface using Streamlit
- Can potentially assist farmers and plant pathologists in real-time scenarios
""")

st.markdown("### ⚙️ Key Technologies Used")
st.write("""
- **TensorFlow & Keras**
- **Streamlit**
- **Matplotlib & Seaborn**
- **NumPy & PIL**
- **Sklearn**
""")

st.markdown("### 🧪 Testing & Inference")
st.write("""
Users can upload leaf images through the Prediction tab to test the model in real-time. The model processes the image, predicts the disease category, and shows confidence levels for its prediction.
""")
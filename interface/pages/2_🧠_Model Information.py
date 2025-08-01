import streamlit as st

# Background Styling
bg_img = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1634912314704-c646c586b131?q=80&w=2670&auto=format&fit=crop&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
}
[data-testid="stHeader"] { background-color: rgba(0, 0, 0, 0); }
[data-testid="stToolbar"] { visibility: hidden; }
</style>
"""
st.markdown(bg_img, unsafe_allow_html=True)

st.title("🧠 Model Information")

st.write("**Model Type**: Convolutional Neural Network (CNN)")
st.write("**Input Shape**: (128, 128, 3)")
st.write("**Output Classes**: 38 plant disease categories")
st.write("**Optimizer**: Adam (learning rate = 0.0001)")
st.write("**Loss Function**: Categorical Crossentropy")
st.write("**Batch Size**: 32")
st.write("**Epochs Trained**: 10")
st.write("**Training Time**: Approximately 78 minutes")

st.markdown("### 🧩 Model Architecture")
st.write("""
    - 5 Convolutional blocks with increasing filters (32 → 512)
    - MaxPooling, Dropout, Flatten, Dense, Softmax...
""")

st.markdown("### 📈 Model Performance")
st.write("The model achieved ~97% accuracy on training data.")
st.image("accuracy.png", caption="Model Accuracy", width=600)


st.code("trained_plant_disease_model.keras\ntrained_plant_disease_model.h5")
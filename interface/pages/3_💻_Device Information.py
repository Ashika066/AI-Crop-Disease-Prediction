import streamlit as st

# Background Styling
bg_img = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1589254065909-b7086229d08c?q=80&w=2574&auto=format&fit=crop&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
}
[data-testid="stHeader"] { background-color: rgba(0, 0, 0, 0); }
[data-testid="stToolbar"] { visibility: hidden; }
</style>
"""
st.markdown(bg_img, unsafe_allow_html=True)

st.title("💻 Device Information")

st.write("**Device**: MacBook Air M1 (2020)")
st.write("**CPU**: Apple M1 (8-core)")
st.write("**GPU**: 7-core integrated GPU")
st.write("**Memory**: 8 GB Unified Memory")
st.write("**Storage**: 256 GB SSD (≈2 GB used for dataset)")
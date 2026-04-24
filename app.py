import streamlit as st
from PIL import Image
from inference import analyze
import tempfile

st.set_page_config(page_title="Eco AI Analyzer", page_icon="🌱")

st.title("🌱 Eco AI Analyzer")
st.write("Upload a product/waste image and estimate its carbon impact.")

uploaded_file = st.file_uploader("Upload image", type=["jpg", "jpeg", "png"])
weight = st.number_input("Weight (kg)", min_value=0.1, value=0.5, step=0.1)

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded image", width=300)

    if st.button("Analyze"):
        # نحفظ image مؤقتاً باش analyze تقراها كـ path
        suffix = "." + uploaded_file.name.split(".")[-1]

        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(uploaded_file.getbuffer())
            temp_path = tmp.name

        result = analyze(temp_path, weight)

        st.subheader("Result")
        st.write("Material:", result["material"])
        st.write("Estimated CO2:", result["co2"], "kg CO2e")
        st.write("Impact:", result["impact"])
        st.write("Recommendation:", result["recommendation"])
import streamlit as st
from PIL import Image
import os

st.set_page_config(layout="wide")

st.title("Multi-Modal Medical Assistant")

# Create uploads directory if it doesn't exist
if not os.path.exists("uploads"):
    os.makedirs("uploads")

col1, col2 = st.columns(2)

with col1:
    st.header("Medical Image")
    uploaded_image = st.file_uploader("Upload a medical image (X-ray, CT, MRI)", type=["png", "jpg", "jpeg"])
    if uploaded_image is not None:
        # Save uploaded image
        image_path = os.path.join("uploads", uploaded_image.name)
        with open(image_path, "wb") as f:
            f.write(uploaded_image.getbuffer())
        
        image = Image.open(uploaded_image)
        st.image(image, caption="Uploaded Image", use_column_width=True)

with col2:
    st.header("Doctor's Report")
    uploaded_report = st.file_uploader("Upload a doctor's report (.txt)", type=["txt"])
    report_text = ""
    if uploaded_report is not None:
        # Save uploaded report
        report_path = os.path.join("uploads", uploaded_report.name)
        with open(report_path, "wb") as f:
            f.write(uploaded_report.getbuffer())
        
        report_text = uploaded_report.getvalue().decode("utf-8")
        st.text_area("Report Content", report_text, height=300)

if st.button("Analyze"):
    if uploaded_image is None or (uploaded_report is None and not report_text):
        st.warning("Please upload both a medical image and a doctor's report.")
    else:
        st.info("Analyzing... Please wait.")
        # Placeholder for analysis logic
        st.header("A) IMAGE FINDINGS")
        st.write("...")

        st.header("B) REPORT vs IMAGE MISMATCH ANALYSIS")
        st.write("...")

        st.header("C) SECOND OPINION (CLINICAL SUMMARY)")
        st.write("...")

st.sidebar.header("About")
st.sidebar.info(
    "This is an AI-powered Multi-Modal Radiology Assistant. "
    "Upload a medical image and the corresponding doctor's report "
    "to get a second opinion."
)

import streamlit as st
import requests

st.title("📄 Intelligent Document Extraction Platform")

document_type = st.selectbox(
    "Select Document Type",
    ["aadhaar", "driving_licence", "passport", "invoice"]
)

uploaded_file = st.file_uploader("Upload document image", type=["png", "jpg", "jpeg"])

if st.button("Extract"):
    if uploaded_file is None:
        st.warning("Please upload a file")
    else:
        files = {
            "file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)
        }
        data = {"document_type": document_type}

        response = requests.post(
            "http://127.0.0.1:8000/extract",
            files=files,
            data=data
        )

        result = response.json()
        st.subheader("Extraction Result")
        st.json(result)
import streamlit as st
import pandas as pd
from PIL import Image
import io

# --- SEO META DATA FOR GOOGLE BOTS ---
st.set_page_config(
    page_title="Free CSV to JSON Converter | Convert Image to PDF Online Securely",
    page_icon="⚡",
    layout="centered"
)

# --- SEO HEADER ---
st.title("🚀 Free Online File Converter & Utility Hub")
st.markdown("""
Welcome to the ultimate web toolkit. Convert files instantly, securely, and completely for free. 
**No registration required, no file size limits, and 100% private** (all processing happens in real-time).
""")

# --- ADVERTISEMENT / MONETIZATION PLACEHOLDER ---
st.markdown("---")
st.caption("☕ *Saved you time? Consider supporting this free tool:* [Buy Me a Coffee](https://buymeacoffee.com)")
# Future Note: You can paste your Google AdSense HTML script right here later
st.markdown("---")

# --- TOOL 1: CSV TO JSON ---
st.header("📊 Fast CSV to JSON Converter Online")
st.markdown("""
Easily transform your Excel or CSV data files into clean, formatted JSON arrays. 
Perfect for software developers, data scientists, and students needing rapid data formatting.
""")

csv_file = st.file_uploader("Upload your .csv file here", type=["csv"], key="csv")
if csv_file is not None:
    df = pd.read_csv(csv_file)
    json_str = df.to_json(orient="records", indent=4)
    st.success("🎉 Conversion successful!")
    st.download_button(
        label="📥 Download Clean JSON File",
        data=json_str,
        file_name="converted_data.json",
        mime="application/json"
    )

st.markdown("---")

# --- TOOL 2: IMAGE TO PDF ---
st.header("🖼️ Free Image to PDF Document Converter")
st.markdown("""
Convert standard photos into clean, professional PDF documents. 
Supports **PNG, JPG, and JPEG** formats. Ideal for submitting official applications, forms, and homework receipts online.
""")

img_file = st.file_uploader("Upload your image (PNG, JPG, JPEG)", type=["png", "jpg", "jpeg"], key="img")
if img_file is not None:
    image = Image.open(img_file)
    pdf_buffer = io.BytesIO()
    image.convert('RGB').save(pdf_buffer, format='PDF')
    st.success("🎉 PDF generated successfully!")
    st.download_button(
        label="📥 Download High-Quality PDF",
        data=pdf_buffer.getvalue(),
        file_name="converted_image.pdf",
        mime="application/pdf"
    )

# --- FOOTER FOR SEO VALUE ---
st.markdown("---")
st.caption("Keywords: Convert CSV to JSON online, free image to PDF converter, secure file tools, online developer utility stack.")

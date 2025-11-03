import streamlit as st
import cv2
import numpy as np
from PIL import Image
import os
from captcha_processor import CaptchaProcessor
import glob

st.set_page_config(page_title="CAPTCHA Breaking System", layout="wide")

st.title("🔓 CAPTCHA Breaking using Image Processing")
st.markdown("### An OCR-based system for solving text CAPTCHAs")

processor = CaptchaProcessor()

tab1, tab2 = st.tabs(["📤 Upload & Process", "📊 Batch Processing"])

# ---------------------- TAB 1: Single CAPTCHA ----------------------
with tab1:
    st.header("Single CAPTCHA Processing")
    
    uploaded_file = st.file_uploader("Upload a CAPTCHA image", type=['png', 'jpg', 'jpeg'])
    
    if uploaded_file is not None:
        temp_path = f"temp_{uploaded_file.name}"
        with open(temp_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Original CAPTCHA")
            original = Image.open(temp_path)
            st.image(original, use_container_width=True)
        
        with st.spinner("Processing CAPTCHA..."):
            result = processor.solve_captcha(temp_path, save_processed=f"processed_captchas/processed_{uploaded_file.name}")
        
        with col2:
            st.subheader("Processed Image")
            st.image(result['processed_image'], use_container_width=True, channels="GRAY")
        
        st.success(f"### Extracted Text: **{result['extracted_text']}**")
        
        st.subheader("Preprocessing Pipeline")
        
        steps_per_row = 3
        steps = result['preprocessing_steps']
        
        for i in range(0, len(steps), steps_per_row):
            cols = st.columns(steps_per_row)
            for j, col in enumerate(cols):
                if i + j < len(steps):
                    step_name, step_img = steps[i + j]
                    with col:
                        st.caption(f"{i+j+1}. {step_name}")
                        if len(step_img.shape) == 3:
                            st.image(step_img, use_container_width=True)
                        else:
                            st.image(step_img, use_container_width=True, channels="GRAY")
        
        vis_img, num_chars = processor.visualize_segmentation(result['processed_image'])
        
        st.subheader("Character Segmentation")
        st.image(vis_img, use_container_width=True, caption=f"Detected {num_chars} character regions")
        
        if os.path.exists(temp_path):
            os.remove(temp_path)

# ---------------------- TAB 2: Batch Processing ----------------------
with tab2:
    st.header("Batch Processing of Sample CAPTCHAs")
    
    sample_files = glob.glob("captcha_samples/*.png")
    
    if sample_files:
        st.info(f"Found {len(sample_files)} sample CAPTCHA images")
        
        if st.button("🚀 Process All Samples", type="primary"):
            results = []
            
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            for idx, sample_path in enumerate(sample_files):
                status_text.text(f"Processing {os.path.basename(sample_path)}...")
                
                try:
                    result = processor.solve_captcha(sample_path)
                    extracted = result['extracted_text']
                    status = "Success" if extracted else "Failed"
                    
                    results.append({
                        'filename': os.path.basename(sample_path),
                        'extracted_text': extracted if extracted else "N/A",
                        'status': status,
                        'path': sample_path
                    })
                except Exception as e:
                    results.append({
                        'filename': os.path.basename(sample_path),
                        'extracted_text': "Error",
                        'status': "Failed",
                        'path': sample_path
                    })
                
                progress_bar.progress((idx + 1) / len(sample_files))
            
            status_text.text("Processing complete!")
            
            st.subheader("Results Summary")
            
            success_count = sum(1 for r in results if r['status'] == 'Success')
            st.metric("Success Rate", f"{success_count}/{len(results)} ({success_count/len(results)*100:.1f}%)")
            
            st.dataframe(results, use_container_width=True)
            
            st.subheader("Sample Results")
            for i in range(min(3, len(results))):
                with st.expander(f"📷 {results[i]['filename']} - Extracted: {results[i]['extracted_text']}"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.image(results[i]['path'], caption="Original", use_container_width=True)
                    with col2:
                        result = processor.solve_captcha(results[i]['path'])
                        st.image(result['processed_image'], caption="Processed", use_container_width=True, channels="GRAY")
    else:
        st.warning("No sample CAPTCHA images found in 'captcha_samples/' directory")
        st.info("Upload your own CAPTCHAs in the first tab or run the generate_captchas.py script to create samples.")

# ---------------------- SIDEBAR ----------------------
st.sidebar.title("About")
st.sidebar.info("""
**CAPTCHA Breaking System**

This project demonstrates image processing and OCR techniques for solving text-based CAPTCHAs.

**Technologies:**
- OpenCV (Image Processing)
- Tesseract OCR (Text Recognition)
- Python & Streamlit

**Team:**
- MSG Swarupa (1CD23IS081)
- Prajwal A N (1CD23IS011)

**Features:**
- Advanced preprocessing pipeline
- Character segmentation
- Batch processing
""")

st.sidebar.markdown("---")
st.sidebar.caption("© 2024 CAPTCHA Breaking Project")

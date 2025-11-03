# Captcha Breaking using Image Processing

A Python-based CAPTCHA breaking system using advanced image processing techniques and Optical Character Recognition (OCR).

## Team Members
- **MSG Swarupa** (1CD23IS081)
- **Prajwal A N** (1CD23IS011)

## Project Overview

This project demonstrates how to break text-based CAPTCHA systems using traditional computer vision techniques combined with modern OCR. The system processes CAPTCHA images through multiple preprocessing stages to enhance text visibility and reduce noise, followed by character recognition using Tesseract OCR.

## Features

- **Advanced Image Preprocessing Pipeline**
  - Grayscale conversion
  - Non-local means denoising
  - Gaussian blur filtering
  - Otsu automatic thresholding
  - Morphological closing operations
  - Median filtering

- **Tesseract OCR Integration**
  - Custom configuration for CAPTCHA text
  - Alphanumeric character recognition
  - Uniform block text mode (PSM 6) optimization

- **Character Segmentation**
  - Contour detection for character isolation
  - Visual bounding box display
  - Character count analysis

- **Interactive Web Interface**
  - Built with Streamlit
  - Single image upload and processing
  - Batch processing of multiple CAPTCHAs
  - Real-time preprocessing visualization
  - PDF report generation

- **Automated PDF Documentation**
  - Complete project report with all sections
  - Abstract, Introduction, Methodology
  - Implementation details and source code
  - Results analysis and applications
  - Conclusion and future work

## Technologies Used

- **Python 3.11** - Core programming language
- **OpenCV (cv2)** - Image processing operations
- **Pytesseract** - OCR engine wrapper
- **Tesseract** - Optical Character Recognition
- **Streamlit** - Web application framework
- **Pillow (PIL)** - Image manipulation
- **NumPy** - Numerical computing
- **ReportLab** - PDF generation

## Installation

All dependencies are already installed in this environment:

```bash
# System dependencies
- tesseract

# Python packages
- opencv-python
- pytesseract
- reportlab
- numpy
- pillow
- streamlit
```

## Usage

### Running the Application

The Streamlit application is configured to run automatically:

```bash
streamlit run app.py --server.port 5000
```

### Using the Web Interface

1. **Single CAPTCHA Processing**
   - Navigate to the "Upload & Process" tab
   - Upload a CAPTCHA image (PNG, JPG, JPEG)
   - View the original and processed images
   - See the extracted text and preprocessing steps
   - Visualize character segmentation

2. **Batch Processing**
   - Navigate to the "Batch Processing" tab
   - Click "Process All Samples" to analyze all CAPTCHA images
   - View success rate and detailed results
   - Expand individual results to see before/after comparison

3. **Generate PDF Report**
   - Navigate to the "Generate PDF Report" tab
   - Review student information
   - Click "Generate PDF Report"
   - Download the comprehensive project documentation

### Generating Sample CAPTCHAs

```bash
python generate_captchas.py
```

This creates 6 sample CAPTCHA images in the `captcha_samples/` directory.

### Running Tests

```bash
python test_and_generate_pdf.py
```

This script:
- Processes all sample CAPTCHA images
- Displays extraction results and success rate
- Generates the complete PDF report

## Project Structure

```
.
├── app.py                      # Main Streamlit application
├── captcha_processor.py        # CAPTCHA processing module
├── pdf_generator.py            # PDF report generation module
├── generate_captchas.py        # Sample CAPTCHA generator
├── test_and_generate_pdf.py   # Testing and PDF generation script
├── captcha_samples/            # Sample CAPTCHA images
├── processed_captchas/         # Processed output images
└── Captcha_Breaking_Project.pdf # Generated project report
```

## How It Works

### 1. Image Preprocessing

The system applies a multi-stage preprocessing pipeline:

```python
1. Grayscale Conversion - Simplify to intensity values
2. Non-local Means Denoising - Remove noise while preserving edges
3. Gaussian Blur - Smooth high-frequency variations
4. Otsu Thresholding - Automatic optimal binarization
5. Morphological Closing - Connect broken character segments
6. Median Filtering - Remove salt-and-pepper noise
```

### 2. Text Extraction

Tesseract OCR is configured for optimal CAPTCHA recognition:

```python
config = '--oem 3 --psm 6 -c tessedit_char_whitelist=0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
```

- `--oem 3`: Use LSTM neural network OCR engine
- `--psm 6`: Treat image as uniform block of text
- `tessedit_char_whitelist`: Restrict to alphanumeric characters

### 3. Character Segmentation

Uses contour detection to identify individual characters:

```python
contours = cv2.findContours(image, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
# Filter by area and dimensions
# Sort left-to-right by x-coordinate
```

## Applications

- **Security Research** - Testing CAPTCHA vulnerabilities
- **Accessibility Tools** - Assisting visually impaired users
- **Automated Testing** - QA automation for CAPTCHA-protected sites
- **Digital Forensics** - Text extraction from degraded images
- **Academic Research** - Studying image processing effectiveness
- **Web Scraping** - Data collection from public sources (with permission)

## Results

The system has been tested on multiple CAPTCHA samples with varying complexity:

- Successfully processes text-based CAPTCHAs
- Handles moderate noise and distortion
- Character segmentation accuracy varies with overlap
- Best results on high-contrast, aligned text

## Limitations

- Heavy distortion reduces accuracy
- Overlapping characters are challenging
- Complex background patterns interfere with recognition
- Severe rotation requires additional preprocessing
- Color-based CAPTCHAs need enhanced segmentation

## Future Improvements

1. **Deep Learning Integration**
   - CNN-LSTM architecture for complex CAPTCHAs
   - Transfer learning with pre-trained models
   - Custom training on specific CAPTCHA types

2. **Enhanced Preprocessing**
   - Automatic parameter tuning
   - Deskewing for rotated text
   - Color-based segmentation

3. **Advanced Features**
   - Real-time video CAPTCHA solving
   - Headless browser integration
   - Multi-language support

4. **Performance Optimization**
   - GPU acceleration for batch processing
   - Parallel processing for multiple images
   - Caching for repeated patterns

## Ethical Considerations

This project is developed for educational and research purposes:

- Understanding CAPTCHA vulnerabilities to improve security
- Accessibility testing and assistance
- Academic research in computer vision

**Unauthorized use to bypass security systems may violate terms of service and laws.**

## License

This project is created for academic purposes as part of a college project.

## Acknowledgments

- OpenCV community for image processing libraries
- Tesseract OCR developers
- Streamlit team for the web framework
- Course instructors and mentors

---

**Project Date:** November 2024  
**Institution:** Cambridge Institute of Technology  
**Course:** Image Processing / Computer Vision

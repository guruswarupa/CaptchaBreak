import cv2
import numpy as np
import pytesseract
import re
from PIL import Image

class CaptchaProcessor:
    def __init__(self):
        self.preprocessing_steps = []
    
    def preprocess_captcha(self, image_path):
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError(f"Could not read image: {image_path}")
        
        self.preprocessing_steps = [("Original", img.copy())]
        
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        self.preprocessing_steps.append(("Grayscale", gray.copy()))
        
        denoised = cv2.fastNlMeansDenoising(gray, None, h=10, templateWindowSize=7, searchWindowSize=21)
        self.preprocessing_steps.append(("Denoised", denoised.copy()))
        
        blurred = cv2.GaussianBlur(denoised, (3, 3), 0)
        self.preprocessing_steps.append(("Gaussian Blur", blurred.copy()))
        
        _, thresh_otsu = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        self.preprocessing_steps.append(("Otsu Thresholding", thresh_otsu.copy()))
        
        kernel = np.ones((2, 2), np.uint8)
        morphed = cv2.morphologyEx(thresh_otsu, cv2.MORPH_CLOSE, kernel)
        self.preprocessing_steps.append(("Morphological Closing", morphed.copy()))
        
        cleaned = cv2.medianBlur(morphed, 3)
        self.preprocessing_steps.append(("Median Filter", cleaned.copy()))
        
        return cleaned
    
    def extract_text(self, processed_image):
        custom_config = r'--oem 3 --psm 6 -c tessedit_char_whitelist=0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
        
        text = pytesseract.image_to_string(processed_image, config=custom_config)
        
        cleaned_text = text.strip().replace(' ', '').replace('\n', '')
        
        return cleaned_text
    
    def solve_captcha(self, image_path, save_processed=None):
        processed = self.preprocess_captcha(image_path)
        
        if save_processed:
            cv2.imwrite(save_processed, processed)
        
        extracted_text = self.extract_text(processed)
        
        return {
            'extracted_text': extracted_text,
            'processed_image': processed,
            'preprocessing_steps': self.preprocessing_steps
        }
    
    def get_character_segmentation(self, processed_image):
        contours, _ = cv2.findContours(
            cv2.bitwise_not(processed_image), 
            cv2.RETR_EXTERNAL, 
            cv2.CHAIN_APPROX_SIMPLE
        )
        
        char_contours = []
        for cnt in contours:
            area = cv2.contourArea(cnt)
            if area > 50:
                x, y, w, h = cv2.boundingRect(cnt)
                if h > 10 and w > 5:
                    char_contours.append((x, y, w, h))
        
        char_contours = sorted(char_contours, key=lambda c: c[0])
        
        return char_contours
    
    def visualize_segmentation(self, processed_image):
        contours = self.get_character_segmentation(processed_image)
        
        vis_image = cv2.cvtColor(processed_image, cv2.COLOR_GRAY2BGR)
        
        for (x, y, w, h) in contours:
            cv2.rectangle(vis_image, (x, y), (x+w, y+h), (0, 255, 0), 2)
        
        return vis_image, len(contours)

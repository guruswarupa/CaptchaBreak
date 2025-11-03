import cv2
import numpy as np
import pytesseract
from PIL import Image

image_path = "captcha_samples/captcha_1.png"

img = cv2.imread(image_path)
print(f"Original image shape: {img.shape}")

cv2.imwrite("debug_1_original.png", img)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite("debug_2_gray.png", gray)

_, thresh_simple = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
cv2.imwrite("debug_3_simple_thresh.png", thresh_simple)

_, thresh_otsu = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
cv2.imwrite("debug_4_otsu_thresh.png", thresh_otsu)

thresh_adaptive = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
cv2.imwrite("debug_5_adaptive_thresh.png", thresh_adaptive)

inverted = cv2.bitwise_not(thresh_otsu)
cv2.imwrite("debug_6_inverted_otsu.png", inverted)

print("\nTesting different OCR configurations:\n")

configs = [
    ('Default', ''),
    ('PSM 6', '--psm 6'),
    ('PSM 7', '--psm 7'),
    ('PSM 8', '--psm 8'),
    ('PSM 7 + whitelist', '--psm 7 -c tessedit_char_whitelist=0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'),
    ('PSM 6 + whitelist', '--psm 6 -c tessedit_char_whitelist=0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'),
]

test_images = [
    ('Gray', gray),
    ('Simple Thresh', thresh_simple),
    ('Otsu Thresh', thresh_otsu),
    ('Adaptive Thresh', thresh_adaptive),
    ('Inverted Otsu', inverted),
]

for img_name, test_img in test_images:
    print(f"\n{img_name}:")
    for config_name, config in configs:
        try:
            text = pytesseract.image_to_string(test_img, config=config).strip().replace('\n', '').replace(' ', '')
            if text:
                print(f"  {config_name:20s}: '{text}'")
        except:
            pass

print("\n\nBest approach analysis completed. Check debug_*.png files.")

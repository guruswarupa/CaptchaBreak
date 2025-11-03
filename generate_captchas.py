import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

def generate_captcha_image(text, filename, width=200, height=80):
    image = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(image)
    
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
    except:
        font = ImageFont.load_default()
    
    for i in range(30):
        x1 = random.randint(0, width)
        y1 = random.randint(0, height)
        x2 = random.randint(0, width)
        y2 = random.randint(0, height)
        draw.line([(x1, y1), (x2, y2)], fill=(220, 220, 220), width=1)
    
    for i in range(60):
        x = random.randint(0, width)
        y = random.randint(0, height)
        draw.point((x, y), fill=(180, 180, 180))
    
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (width - text_width) // 2 + 5
    y = (height - text_height) // 2
    
    for i, char in enumerate(text):
        offset_x = random.randint(-2, 2)
        offset_y = random.randint(-2, 2)
        char_bbox = draw.textbbox((0, 0), char, font=font)
        char_width = char_bbox[2] - char_bbox[0]
        char_x = x + (i * (char_width + 2)) + offset_x
        char_y = y + offset_y
        draw.text((char_x, char_y), char, font=font, fill=(0, 0, 0))
    
    image = image.filter(ImageFilter.GaussianBlur(radius=0.3))
    
    image.save(filename)
    print(f"Generated: {filename}")

if __name__ == "__main__":
    captcha_texts = [
        "5XE2N",
        "8AKP4",
        "M7G3Q",
        "4BYW9",
        "6TH2K",
        "9RLP5",
        "Z3X8J",
        "N1C6V",
        "D4F7S",
        "W2M9H"
    ]
    
    os.makedirs("captcha_samples", exist_ok=True)
    
    for i, text in enumerate(captcha_texts, 1):
        filename = f"captcha_samples/captcha_{i}.png"
        generate_captcha_image(text, filename)
    
    print(f"\nGenerated {len(captcha_texts)} CAPTCHA images in captcha_samples/")

import cv2
import pytesseract
import os

# ĐƯỜNG DẪN TESSERACT 
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def extract_text_from_image(image_path):
    """
    OCR siêu chính xác!
    """
    # Bước 1: Đọc ảnh
    img = cv2.imread(image_path)
    if img is None:
        return "Lỗi: Không tìm thấy hoặc đọc được ảnh!"

    # Bước 2: Tiền xử lý 
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 3)
    gray = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                 cv2.THRESH_BINARY, 31, 2)

    # Bước 3: Nhận dạng văn bản 
    custom_config = r'--oem 3 --psm 6 -l eng+vie'
    text = pytesseract.image_to_string(gray, config=custom_config)

    return text.strip() if text.strip() else "Không nhận diện được văn bản nào trong ảnh."
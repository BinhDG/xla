from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from translate import Translator
from deep_translator import GoogleTranslator
from ocr import extract_text_from_image
from animal_detect import predict_animal
from enhance import sharpen_image_process
import requests
# venv\Scripts\activate
app = Flask(__name__)
CORS(app)  # Cho phép React gọi API

# Thư mục lưu ảnh
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Dịch văn bản bằng LibreTranslate (miễn phí)
import requests
import json

def translate_text(text, target_lang='vi'):
    if not text.strip():
        return text

    try:
        # Sử dụng GoogleTranslator từ deep_translator mạnh hơn và hỗ trợ văn bản dài tốt hơn
        translator = GoogleTranslator(source='auto', target=target_lang)
        result = translator.translate(text)
        return result
    except Exception as e:
        print("Lỗi dịch:", e)
        return text



@app.route('/api/ocr-translate', methods=['POST'])
def ocr_translate():
    if 'image' not in request.files:
        return jsonify({"error": "Không có ảnh"}), 400

    file = request.files['image']
    lang = request.form.get('lang', 'vi')

    if file.filename == '':
        return jsonify({"error": "Chưa chọn file"}), 400

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    # Dùng đúng hàm OCR của bạn!
    extracted_text = extract_text_from_image(filepath)
    translated_text = translate_text(extracted_text, lang)

    image_url = f"http://127.0.0.1:5000/uploads/{filename}"

    return jsonify({
        "original": extracted_text,
        "translated": translated_text,
        "imageUrl": image_url
        # print("Text OCR:", extracted_text[:100])
        # print("Lang:", lang)
        # print("Translated:", translated_text[:100])

    })
    
@app.route('/api/enhance-image', methods=['POST'])
def enhance_image_endpoint():
    if 'image' not in request.files:
        return jsonify({"error": "Không có ảnh"}), 400

    file = request.files['image']
    if file.filename == '':
        return jsonify({"error": "Chưa chọn file"}), 400

    # Lưu ảnh gốc
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    # Xử lý làm nét ảnh
    enhanced_filename = sharpen_image_process(filepath)
    
    if not enhanced_filename:
        return jsonify({"error": "Lỗi xử lý ảnh"}), 500

    # Tạo URL để frontend hiển thị
    original_url = f"http://127.0.0.1:5000/uploads/{filename}"
    enhanced_url = f"http://127.0.0.1:5000/uploads/{enhanced_filename}"

    return jsonify({
        "originalUrl": original_url,
        "enhancedUrl": enhanced_url
    })
@app.route('/api/detect-animal', methods=['POST'])
def detect_animal_endpoint():
    if 'image' not in request.files:
        return jsonify({"error": "Không có ảnh"}), 400

    file = request.files['image']
    if file.filename == '':
        return jsonify({"error": "Chưa chọn file"}), 400

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    # Gọi hàm nhận diện
    result_text = predict_animal(filepath)
    
    image_url = f"http://127.0.0.1:5000/uploads/{filename}"

    return jsonify({
        "imageUrl": image_url,
        "result": result_text
    })

# Phục vụ ảnh đã upload
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# Danh sách ngôn ngữ (tránh lỗi mạng)
@app.route('/api/languages')
def get_languages():
    languages = [
        {"code": "vi", "name": "Tiếng Việt"},
        {"code": "en", "name": "English"},
        {"code": "ja", "name": "Japanese"},
        {"code": "ko", "name": "Korean"},
        {"code": "zh", "name": "Chinese Simplified"},
        {"code": "fr", "name": "French"},
        {"code": "es", "name": "Spanish"},
        {"code": "de", "name": "German"},
        {"code": "ru", "name": "Russian"},
        {"code": "th", "name": "Thai"},
        {"code": "ar", "name": "Arabic"},
        {"code": "hi", "name": "Hindi"},
        {"code": "pt", "name": "Portuguese"},
        {"code": "it", "name": "Italian"},
    ]
    return jsonify(languages)

if __name__ == '__main__':
    print("Backend Python OCR siêu chính xác đang chạy tại http://127.0.0.1:5000")
    app.run(port=5000, debug=True)
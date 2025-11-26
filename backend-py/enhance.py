import cv2
import numpy as np
import os

def sharpen_image_process(image_path, method='unsharp'):
    """
    Hàm làm nét ảnh hỗ trợ 2 phương pháp trong tài liệu Chapter 3:
    1. 'laplacian': Dùng ma trận lọc (đúng lý thuyết cơ bản, nhưng hơi nhiễu).
    2. 'unsharp': Dùng Unsharp Masking (đúng phần nâng cao, ảnh đẹp, mượt).
    """
    # 1. Đọc ảnh
    img = cv2.imread(image_path)
    if img is None:
        return None

    if method == 'laplacian':
        # --- CÁCH 1: DÙNG KERNEL (LAPLACIAN) ---
        # Đây là công thức ma trận thường gặp trong slide Chapter 3
        # Ma trận này là kết quả của: Ảnh gốc - (Laplacian của ảnh)
        kernel = np.array([[0, -1, 0],
                           [-1, 5, -1],
                           [0, -1, 0]])
        sharpened = cv2.filter2D(img, -1, kernel)
        
    else: # Default: Unsharp Masking
        # --- CÁCH 2: UNSHARP MASKING (KHUYÊN DÙNG) ---
        # Công thức: g(x,y) = f(x,y) + k * g_mask(x,y)
        # Trong đó g_mask = f(x,y) - f_blurred(x,y)
        
        # B1: Tạo ảnh mờ (Low pass)
        gaussian = cv2.GaussianBlur(img, (9, 9), 10.0)
        
        # B2: Áp dụng công thức Unsharp Masking
        # addWeighted: img * 1.5 + gaussian * (-0.5) + 0
        # Tương đương: img + 0.5 * (img - gaussian)
        sharpened = cv2.addWeighted(img, 1.5, gaussian, -0.5, 0)
        
        # (Tùy chọn) Tăng nhẹ chi tiết để ảnh trong hơn
        sharpened = cv2.detailEnhance(sharpened, sigma_s=10, sigma_r=0.15)

    # Lưu ảnh mới
    directory, filename = os.path.split(image_path)
    name, ext = os.path.splitext(filename)
    
    # Đặt tên file có thêm hậu tố phương pháp để dễ phân biệt
    suffix = "laplacian" if method == 'laplacian' else "unsharp"
    new_filename = f"{name}_{suffix}{ext}"
    new_path = os.path.join(directory, new_filename)
    
    cv2.imwrite(new_path, sharpened)
    
    return new_filename
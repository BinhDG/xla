import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import axios from 'axios';

const EnhancePage = () => {
  const [selectedImage, setSelectedImage] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleImageUpload = async (e) => {
    const file = e.target.files[0];
    if (!file) return;
    
    // Hiển thị ảnh xem trước ngay lập tức
    setSelectedImage(URL.createObjectURL(file));
    setResult(null); // Reset kết quả cũ
    setLoading(true);

    const formData = new FormData();
    formData.append('image', file);

    try {
      // Gọi API Backend
      const response = await axios.post('http://127.0.0.1:5000/api/enhance-image', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      setResult(response.data);
    } catch (error) {
      console.error("Lỗi:", error);
      alert("Có lỗi khi xử lý ảnh!");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page-container">
      <Link to="/" className="back-button">⬅ Quay về Trang chủ</Link>
      
      <h1 style={{ textAlign: 'center', color: '#2c3e50' }}>✨ Làm Nét & Mịn Ảnh</h1>
      
      {/* Khu vực upload */}
      <div style={{ textAlign: 'center', marginBottom: '30px' }}>
        <input 
            type="file" 
            accept="image/*" 
            onChange={handleImageUpload} 
            id="file-upload"
            style={{ display: 'none' }}
        />
        <label htmlFor="file-upload" className="upload-btn">
            {loading ? "Đang xử lý..." : "📂 Chọn ảnh từ máy tính"}
        </label>
      </div>

      {/* Khu vực hiển thị kết quả */}
      <div className="compare-container">
        
        {/* Ảnh gốc */}
        {selectedImage && (
            <div className="image-box">
                <h3>Ảnh Gốc</h3>
                <img src={selectedImage} alt="Original" />
            </div>
        )}

        {/* Mũi tên chỉ hướng */}
        {result && <div className="arrow">➡</div>}

        {/* Ảnh kết quả */}
        {result && (
            <div className="image-box">
                <h3>Ảnh Đã Làm Nét</h3>
                <img src={result.enhancedUrl} alt="Enhanced" className="enhanced-img" />
                <a href={result.enhancedUrl} download className="download-btn">⬇ Tải về</a>
            </div>
        )}
      </div>
    </div>
  );
};

export default EnhancePage;
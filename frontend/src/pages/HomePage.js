import React from 'react';
import { useNavigate } from 'react-router-dom';

const HomePage = () => {
  const navigate = useNavigate();

  return (
    <div className="home-container">
      <header className="home-header">
        <h1>Trung Tâm Tiện Ích AI</h1>
        <p>Chọn một công cụ để bắt đầu</p>
      </header>

      <div className="features-grid">
        {/* Card 1: Chức năng OCR */}
        <div className="feature-card" onClick={() => navigate('/ocr')}>
          <div className="icon">📸</div>
          <h3>Dịch Ảnh (OCR)</h3>
          <p>Trích xuất và dịch văn bản từ hình ảnh tự động.</p>
        </div>

        {/* Card 2: Chức năng Làm Nét Ảnh (Đã sửa) */}
        <div className="feature-card" onClick={() => navigate('/enhance')}>
          <div className="icon">✨</div>
          <h3>Làm Nét Ảnh</h3>
          <p>Tăng độ sắc nét và chi tiết cho hình ảnh bị mờ.</p>
        </div>

        {/* Card 3: Placeholder */}
        <div className="feature-card" onClick={() => navigate('/animal')}>
          <div className="icon">🐼</div>
          <h3>Nhận Diện Con Vật</h3>
          <p>Sử dụng AI để biết đây là con vật gì.</p>
        </div>
      </div>
    </div>
  );
};

export default HomePage;
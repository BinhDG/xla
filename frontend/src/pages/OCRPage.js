import React from 'react';
import Translator from '../components/Translator'; // Sửa đường dẫn import
import { Link } from 'react-router-dom';

const OCRPage = () => {
  return (
    <div className="page-container">
      {/* Nút quay về Home */}
      <Link to="/" className="back-button">⬅ Quay về Trang chủ</Link>
      
      <h1 style={{ textAlign: 'center', margin: '20px', color: '#2c3e50', fontSize: '28px' }}>
        Dịch Văn Bản Từ Ảnh
      </h1>
      <Translator />
    </div>
  );
};

export default OCRPage;
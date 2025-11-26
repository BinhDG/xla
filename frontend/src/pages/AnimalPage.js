import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import axios from 'axios';

const AnimalPage = () => {
  const [selectedImage, setSelectedImage] = useState(null);
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);

  const handleImageUpload = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    setSelectedImage(URL.createObjectURL(file));
    setResult("");
    setLoading(true);

    const formData = new FormData();
    formData.append('image', file);

    try {
      const response = await axios.post('http://127.0.0.1:5000/api/detect-animal', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      setResult(response.data.result);
    } catch (error) {
      console.error(error);
      alert("Lỗi nhận diện!");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page-container">
      <Link to="/" className="back-button">⬅ Quay về Trang chủ</Link>
      
      <h1 style={{ textAlign: 'center', color: '#e67e22' }}>🐶 Nhận Diện Con Vật</h1>
      
      <div style={{ textAlign: 'center', marginBottom: '30px' }}>
        <input type="file" accept="image/*" onChange={handleImageUpload} id="animal-upload" style={{ display: 'none' }} />
        <label htmlFor="animal-upload" className="upload-btn" style={{backgroundColor: '#e67e22'}}>
            {loading ? "Đang suy nghĩ..." : "🐾 Tải ảnh con vật lên"}
        </label>
      </div>

      {selectedImage && (
        <div style={{ textAlign: 'center', marginTop: '20px' }}>
            <img src={selectedImage} alt="Animal" style={{ maxWidth: '400px', borderRadius: '10px', boxShadow: '0 4px 10px rgba(0,0,0,0.1)' }} />
            
            {result && (
                <div style={{ marginTop: '20px', padding: '15px', background: '#fff', borderRadius: '10px', display: 'inline-block', border: '2px solid #e67e22' }}>
                    <h2 style={{ margin: 0, color: '#d35400' }}>{result}</h2>
                </div>
            )}
        </div>
      )}
    </div>
  );
};

export default AnimalPage;
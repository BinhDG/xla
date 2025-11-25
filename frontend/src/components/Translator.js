import React, { useState, useEffect } from 'react';

const Translator = () => {
  const [image, setImage] = useState(null);
  const [preview, setPreview] = useState(null);
  const [translated, setTranslated] = useState('');
  const [loading, setLoading] = useState(false);
  const [targetLang, setTargetLang] = useState('vi');
  const [showLangList, setShowLangList] = useState(false);
  const [languages, setLanguages] = useState([]);

  useEffect(() => {
    fetch('http://127.0.0.1:5000/api/languages')
      .then(res => res.json())
      .then(data => setLanguages(Array.isArray(data) ? data : []))
      .catch(() => console.log("Không tải được danh sách ngôn ngữ"));
  }, []);

  const handleImageChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      setImage(file);
      setPreview(URL.createObjectURL(file));
      setTranslated('');
    }
  };

  const handleTranslate = async () => {
    if (!image) return alert("Vui lòng chọn ảnh!");

    setLoading(true);
    const formData = new FormData();
    formData.append('image', image);
    formData.append('lang', targetLang);

    try {
      const res = await fetch('http://127.0.0.1:5000/api/ocr-translate', {
        method: 'POST',
        body: formData
      });
      const data = await res.json();
      console.log("Kết quả từ backend:", data);
      setTranslated(data.translated || data.original || data.error || 'Không có kết quả gì cả');
      if (data.imageUrl) setPreview(data.imageUrl);
    } catch (err) {
      setTranslated('Lỗi kết nối đến backend Python');
    } finally {
      setLoading(false);
    }
  };

  const getLangName = (code) => {
    const lang = languages.find(l => l.code === code);
    return lang ? `${lang.name} (${code})` : code.toUpperCase();
  };

  return (
    <div style={{ display: 'flex', gap: '40px', padding: '20px', maxWidth: '1600px', margin: '0 auto' }}>
      {/* Bên trái - Ảnh */}
      <div style={{ flex: 1 }}>
        <div style={{
          height: '560px',
          border: '6px dashed #fff',
          borderRadius: '25px',
          background: 'rgba(255,255,255,0.15)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          overflow: 'hidden'
        }}>
          {preview ? (
            <img src={preview} alt="Preview" style={{ maxWidth: '100%', maxHeight: '100%', borderRadius: '18px' }} />
          ) : (
            <p style={{ color: 'white', fontSize: '26px', fontWeight: 'bold' }}>Chưa chọn ảnh</p>
          )}
        </div>
        <div style={{ textAlign: 'center', marginTop: '25px' }}>
          <input type="file" accept="image/*" onChange={handleImageChange} id="upload" style={{ display: 'none' }} />
          <label htmlFor="upload" style={{
            padding: '18px 45px',
            background: '#fff',
            color: '#e74c3c',
            borderRadius: '50px',
            cursor: 'pointer',
            fontSize: '20px',
            fontWeight: 'bold',
            boxShadow: '0 12px 25px rgba(0,0,0,0.3)'
          }}>
            Chọn ảnh từ máy tính
          </label>
        </div>
      </div>

      {/* Bên phải - Kết quả */}
      <div style={{ flex: 1, display: 'flex', flexDirection: 'column' }}>
        <h2 style={{ color: 'black', margin: '0 0 15px 0', fontSize: '28px' }}>Kết quả dịch:</h2>
        <div style={{
          flex: 1,
          background: 'white',
          borderRadius: '25px',
          padding: '30px',
          fontSize: '19px',
          lineHeight: '1.8',
          boxShadow: '0 20px 40px rgba(0,0,0,0.2)',
          overflowY: 'auto'
        }}>
          {loading ? 'Đang xử lý bằng Python OCR... (5-12s)' : translated || 'Kết quả sẽ hiện ở đây sau khi nhấn DỊCH'}
        </div>

        <div style={{ marginTop: '25px', display: 'flex', gap: '20px' }}>
          <div style={{ position: 'relative', flex: 1 }}>
            <button onClick={() => setShowLangList(!showLangList)} style={{
              width: '100%',
              padding: '18px',
              background: 'white',
              border: '4px solid #fff',
              borderRadius: '50px',
              fontSize: '18px',
              fontWeight: 'bold',
              color: '#2c3e50'
            }}>
              {getLangName(targetLang)} {showLangList ? '▼' : '▲'}
            </button>

            {/* Dropdown mở lên trên - ĐẸP HOÀN HẢO */}
            {showLangList && languages.length > 0 && (
              <div style={{
                position: 'absolute',
                bottom: '100%',
                left: 0,
                right: 0,
                background: 'white',
                border: '4px solid #fff',
                borderRadius: '20px',
                maxHeight: '320px',
                overflowY: 'auto',
                zIndex: 1000,
                marginBottom: '12px',
                boxShadow: '0 -10px 30px rgba(0,0,0,0.25)',
                transform: 'translateY(-8px)',
              }}>
                {languages.map(lang => (
                  <div
                    key={lang.code}
                    onClick={() => {
                      setTargetLang(lang.code);
                      setShowLangList(false);
                    }}
                    style={{
                      padding: '16px 20px',
                      cursor: 'pointer',
                      background: targetLang === lang.code ? '#e74c3c' : 'white',
                      color: targetLang === lang.code ? 'white' : '#333',
                      fontWeight: 'bold',
                      transition: 'background 0.2s',
                    }}
                    onMouseEnter={(e) => {
                      if (targetLang !== lang.code) e.currentTarget.style.background = '#f8f9fa';
                    }}
                    onMouseLeave={(e) => {
                      if (targetLang !== lang.code) e.currentTarget.style.background = 'white';
                    }}
                  >
                    {lang.name} ({lang.code})
                  </div>
                ))}
              </div>
            )}
          </div>

          <button onClick={handleTranslate} disabled={loading || !image} style={{
            padding: '18px 60px',
            background: '#e74c3c',
            color: 'white',
            border: 'none',
            borderRadius: '50px',
            fontSize: '22px',
            fontWeight: 'bold',
            cursor: loading || !image ? 'not-allowed' : 'pointer',
            boxShadow: '0 12px 25px rgba(231, 76, 60, 0.5)'
          }}>
            {loading ? 'ĐANG DỊCH...' : 'DỊCH'}
          </button>
        </div>
      </div>
    </div>
  );
};

export default Translator;
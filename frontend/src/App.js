import React from 'react';
import Translator from './components/Translator';
import './App.css';

function App() {
  return (
    <div className="App">
      <h1 style={{ textAlign: 'center', margin: '20px', color: '#2c3e50', fontSize: '28px' }}>
        Dịch Văn Bản Từ Ảnh
      </h1>
      <Translator />
    </div>
  );
}

export default App;
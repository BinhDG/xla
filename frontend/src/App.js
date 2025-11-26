import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import HomePage from './pages/HomePage';
import OCRPage from './pages/OCRPage';
import './App.css'; // Import CSS toàn cục
import EnhancePage from './pages/EnhancePage';
import AnimalPage from './pages/AnimalPage';
function App() {
  return (
    <Router>
      <div className="App">
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/ocr" element={<OCRPage />} />
          <Route path="/enhance" element={<EnhancePage />} />
          <Route path="/animal" element={<AnimalPage />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
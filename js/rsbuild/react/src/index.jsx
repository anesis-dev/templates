import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';
import './index.css';
// anesis:top-imports

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
  <React.StrictMode>
    {/* anesis:providers-start */}
    <App />
    {/* anesis:providers-end */}
  </React.StrictMode>,
);

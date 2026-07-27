import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';
import './index.css';
// anesis:top-imports

const rootEl = document.getElementById('root');
if (rootEl) {
  const root = ReactDOM.createRoot(rootEl);
  root.render(
    <React.StrictMode>
      {/* anesis:providers-start */}
      <App />
      {/* anesis:providers-end */}
    </React.StrictMode>,
  );
}

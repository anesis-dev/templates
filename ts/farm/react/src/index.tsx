import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { Main } from './main';
import './index.css'
// anesis:top-imports

const container = document.querySelector('#root') as Element;
const root = createRoot(container);

root.render(
  <StrictMode>
    {/* anesis:providers-start */}
    <Main />
    {/* anesis:providers-end */}
  </StrictMode>,
);

import { defineConfig } from '@farmfe/core';
import electron from '@farmfe/js-plugin-electron';
// anesis:top-imports

export default defineConfig({
  plugins: [
    '@farmfe/plugin-react',
    electron({
      main: {
        input: 'electron/main.ts',
      },
      preload: {
        input: 'electron/preload.ts',
      },
    }),
    // anesis:build-plugins
  ]
});

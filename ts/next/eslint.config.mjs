import nextConfig from 'eslint-config-next';

/** @type {import('eslint').Linter.Config[]} */
const config = [
  ...nextConfig,
  {
    ignores: ['.next/**', 'out/**', 'build/**'],
  },
];

export default config;

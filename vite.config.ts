import react from '@vitejs/plugin-react';
import { defineConfig, type Plugin } from 'vite';

// the WebAssembly compilers need a cross-origin isolated page (SharedArrayBuffer)
const isolation = {
  'Cross-Origin-Opener-Policy': 'same-origin',
  'Cross-Origin-Embedder-Policy': 'require-corp',
  'Cross-Origin-Resource-Policy': 'same-origin',
};

/** php-wasm imports its .wasm as a plain URL (a bundler convention Vite spells "?url") */
const phpWasmUrl: Plugin = {
  name: 'php-wasm-url',
  enforce: 'pre',
  transform(code, id) {
    if (/php_8_4\.js(\?.*)?$/.test(id)) return code.replace(/from '(\.\/[\d_]+\/php_8_4\.wasm)'/, "from '$1?url'");
  },
};

export default defineConfig({
  base: './',
  plugins: [react(), phpWasmUrl],
  server: { headers: isolation },
  preview: { headers: isolation },
  worker: { format: 'es', plugins: () => [phpWasmUrl] },
  build: { target: 'es2022', chunkSizeWarningLimit: 12000 },
  // php-wasm is served as-is, but its CommonJS helper `ini` needs Vite's conversion in development
  optimizeDeps: { exclude: ['@wasm-oj/browser', 'pyodide', '@php-wasm/universal'], include: ['@php-wasm/universal > ini'] },
  test: { environment: 'jsdom', include: ['tests/**/*.test.ts', 'tests/**/*.test.tsx'] },
} as never);

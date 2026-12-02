import { defineConfig } from 'vite';

export default defineConfig({
  build: {
    target: 'es2020',
    outDir: 'dist',
    assetsInlineLimit: 0,
    chunkSizeWarningLimit: 900,
    rollupOptions: {
      // three.js in its own file: it changes rarely, so returning visitors keep it cached
      output: { manualChunks: { three: ['three'] } },
    },
  },
});

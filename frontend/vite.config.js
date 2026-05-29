import { defineConfig } from 'vite';

// Note: Vite serves frontend/index.html at the dev root. If you see a 404 at the root,
// ensure an index.html exists at the frontend project root and that the dev server is running.
import react from '@vitejs/plugin-react';

export default defineConfig({
	plugins: [react()],
	server: {
		port: 3000,
		open: true,
	},
	build: {
		outDir: 'dist',
	},
});
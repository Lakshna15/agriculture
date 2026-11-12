import { defineConfig } from '@playwright/test'

import baseConfig from './playwright.config.ts'

// The same browser, backend and dev server as the browser tests, running only
// the script that saves the application screenshots.
export default defineConfig({
  ...baseConfig,
  testMatch: 'capture-screenshots.ts',
  reporter: 'list',
})

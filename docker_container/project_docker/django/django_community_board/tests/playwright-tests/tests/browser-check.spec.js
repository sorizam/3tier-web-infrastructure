const { test, expect } = require('@playwright/test');

test('Chromium 브라우저 실행 확인', async ({ page }) => {
  await page.setContent('<h1>Playwright Test</h1>');

  await expect(
    page.locator('h1')
  ).toHaveText('Playwright Test');
});

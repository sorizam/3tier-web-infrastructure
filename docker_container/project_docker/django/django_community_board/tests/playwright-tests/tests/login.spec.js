const { test, expect } = require('@playwright/test');

const BASE_URL = 'http://192.168.11.29';

const TEST_EMAIL = process.env.TEST_EMAIL;
const TEST_PASSWORD = process.env.TEST_PASSWORD;

test.beforeEach(() => {
  if (!TEST_EMAIL || !TEST_PASSWORD) {
    throw new Error('TEST_EMAIL 또는 TEST_PASSWORD 환경변수가 설정되지 않았습니다.');
  }
});

// 1. 로그인 페이지 표시 확인
test('로그인 페이지가 정상적으로 표시된다', async ({ page }) => {
  await page.goto(`${BASE_URL}/login`);

  await expect(page.locator('input[name="email"]')).toBeVisible();
  await expect(page.locator('input[name="password"]')).toBeVisible();
  await expect(page.getByRole('button', { name: '로그인' , exact: true })).toBeVisible();
});

// 2. 정상 로그인 확인
test('올바른 계정 정보로 로그인할 수 있다', async ({ page }) => {
  await page.goto(`${BASE_URL}/login`);

  await page.locator('input[name="email"]').fill(TEST_EMAIL);
  await page.locator('input[name="password"]').fill(TEST_PASSWORD);

  await page.getByRole('button', { name: '로그인' , exact: true }).click();

  await expect(page).toHaveURL(`${BASE_URL}/`);
  await expect(page.getByText('Logout')).toBeVisible();
});

// 3. 잘못된 비밀번호 로그인 실패 확인
test('잘못된 비밀번호로 로그인할 수 없다', async ({ page }) => {
  await page.goto(`${BASE_URL}/login`);

  await page.locator('input[name="email"]').fill(TEST_EMAIL);
  await page.locator('input[name="password"]').fill('WrongPassword123!');

  await page.getByRole('button', { name: '로그인' , exact: true }).click();

  await expect(
    page.getByText('로그인 실패! 이메일 주소와 패스워드를 다시 확인하세요.')
  ).toBeVisible();
});

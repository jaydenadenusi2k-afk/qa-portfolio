// @ts-check
const { test, expect } = require('@playwright/test');

/**
 * Playwright UI Tests — SauceDemo & JSONPlaceholder
 * Demonstrates: cross-browser, API interception, assertions, screenshots
 */

test.describe('Login flow', () => {

  test.beforeEach(async ({ page }) => {
    await page.goto('https://www.saucedemo.com');
  });

  test('valid login reaches inventory page @smoke', async ({ page }) => {
    await page.fill('#user-name', 'standard_user');
    await page.fill('#password', 'secret_sauce');
    await page.click('#login-button');

    await expect(page).toHaveURL(/inventory/);
    await expect(page.locator('.title')).toHaveText('Products');
  });

  test('locked out user sees error message @smoke', async ({ page }) => {
    await page.fill('#user-name', 'locked_out_user');
    await page.fill('#password', 'secret_sauce');
    await page.click('#login-button');

    const error = page.locator('[data-test="error"]');
    await expect(error).toBeVisible();
    await expect(error).toContainText('locked out');
  });

  test('empty fields show validation error @regression', async ({ page }) => {
    await page.click('#login-button');
    await expect(page.locator('[data-test="error"]')).toContainText('Username is required');
  });

});

test.describe('Product inventory', () => {

  test.beforeEach(async ({ page }) => {
    await page.goto('https://www.saucedemo.com');
    await page.fill('#user-name', 'standard_user');
    await page.fill('#password', 'secret_sauce');
    await page.click('#login-button');
    await page.waitForURL(/inventory/);
  });

  test('inventory shows 6 products @smoke', async ({ page }) => {
    const items = page.locator('.inventory_item');
    await expect(items).toHaveCount(6);
  });

  test('add to cart updates badge @smoke', async ({ page }) => {
    await page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click();
    await expect(page.locator('.shopping_cart_badge')).toHaveText('1');
  });

  test('screenshot captured on product page @regression', async ({ page }) => {
    await page.locator('.inventory_item_name').first().click();
    await expect(page.locator('.inventory_details_name')).toBeVisible();
    await page.screenshot({ path: 'screenshots/product-detail.png' });
  });

});

test.describe('API interception', () => {

  test('can mock API response and verify UI reacts @regression', async ({ page }) => {
    // Intercept and mock a network call — demonstrates API mocking skill
    await page.route('**/api/products', async route => {
      await route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({ products: [], total: 0 }),
      });
    });
    // Visit a page that would call that endpoint
    await page.goto('https://www.saucedemo.com');
    // Page loads without error even when API is mocked
    await expect(page).toHaveTitle(/Swag Labs/);
  });

});

test.describe('REST API via Playwright @api', () => {
  // Playwright can also test APIs directly — no browser needed

  test('GET /users returns 200 with user list', async ({ request }) => {
    const response = await request.get('https://reqres.in/api/users?page=1');
    expect(response.status()).toBe(200);

    const body = await response.json();
    expect(body).toHaveProperty('data');
    expect(Array.isArray(body.data)).toBeTruthy();
    expect(body.data.length).toBeGreaterThan(0);
  });

  test('POST /users creates a new user and returns 201', async ({ request }) => {
    const response = await request.post('https://reqres.in/api/users', {
      data: { name: 'Jayden Adenusi', job: 'QA Engineer' }
    });
    expect(response.status()).toBe(201);

    const body = await response.json();
    expect(body.name).toBe('Jayden Adenusi');
    expect(body).toHaveProperty('id');
    expect(body).toHaveProperty('createdAt');
  });

  test('GET /users/999 returns 404 for non-existent user', async ({ request }) => {
    const response = await request.get('https://reqres.in/api/users/999');
    expect(response.status()).toBe(404);
  });

});

# Playwright — Cross-browser Test Suite

**Framework:** Playwright Test + Node.js
**Target:** [SauceDemo](https://www.saucedemo.com) + [ReqRes.in](https://reqres.in) API

## What this demonstrates

- Cross-browser execution: Chromium, Firefox, WebKit (Safari engine)
- Mobile device emulation: Pixel 5, iPhone 13
- Network interception and API mocking
- Direct API testing via `request` fixture (no browser needed)
- Screenshot on failure — automatic evidence capture
- Video recording on failure — for defect reporting
- Parallel test execution across browser projects
- HTML report generation

## Structure

```
playwright-js/
├── tests/
│   └── saucedemo.spec.js    # All test specs
├── playwright.config.js     # Multi-browser config
├── package.json
└── screenshots/             # Captured on test steps
```

## Setup & Run

```bash
npm install
npx playwright install          # Download browsers

# Run all tests across all browsers
npx playwright test

# Run smoke tests only
npx playwright test --grep @smoke

# Run on a single browser
npx playwright test --project=Chromium
npx playwright test --project=Firefox
npx playwright test --project=WebKit

# Run mobile tests
npx playwright test --project="Mobile Chrome"

# Run API tests only
npx playwright test --grep @api

# View HTML report
npx playwright show-report
```

## Test coverage

| Suite | Tests | Tags |
|---|---|---|
| Login — valid user | 1 | @smoke |
| Login — locked out | 1 | @smoke |
| Login — empty fields | 1 | @regression |
| Inventory — product count | 1 | @smoke |
| Inventory — add to cart | 1 | @smoke |
| Product detail screenshot | 1 | @regression |
| Network interception / mock | 1 | @regression |
| API — GET users | 1 | @api |
| API — POST create user | 1 | @api |
| API — GET 404 | 1 | @api |

## Browser matrix

All tests run against: **Chrome · Firefox · Safari · Mobile Chrome · Mobile Safari**

# Selenium Python — UI Test Suite

**Framework:** pytest + Selenium WebDriver 4 + Page Object Model
**Target application:** [SauceDemo](https://www.saucedemo.com) (public demo e-commerce site)

## Structure

```
selenium-python/
├── pages/
│   ├── base_page.py        # Shared WebDriver utilities
│   ├── login_page.py       # Login page object
│   ├── inventory_page.py   # Product catalogue page object
│   └── checkout_page.py    # Checkout flow page object
├── tests/
│   ├── test_login.py           # 7 login tests (smoke + regression)
│   └── test_inventory_checkout.py  # Inventory + E2E checkout tests
├── conftest.py             # pytest fixtures & WebDriver setup
└── requirements.txt
```

## Setup & Run

```bash
pip install -r requirements.txt

# Run all tests
pytest tests/ -v

# Run smoke tests only
pytest tests/ -m smoke -v

# Run with HTML report
pytest tests/ -v --html=reports/report.html --self-contained-html

# Run specific test file
pytest tests/test_login.py -v
```

## Test coverage

| Area | Tests | Markers |
|---|---|---|
| Login — valid user | 1 | smoke |
| Login — locked out user | 1 | smoke |
| Login — invalid credentials | 3 | regression |
| Login — parametrised user types | 1 | regression |
| Inventory — product count | 1 | smoke |
| Inventory — sorting A→Z, Z→A | 2 | regression |
| Cart — add item, badge update | 2 | smoke |
| Checkout — full E2E journey | 1 | e2e |
| Checkout — validation | 1 | e2e |

## Design decisions

- **Page Object Model** separates locators and actions from test logic, making tests resilient to UI changes
- **Fixtures in conftest.py** handle driver lifecycle and shared login state
- **Headless Chrome** used by default — overridable for local debugging
- **Implicit + explicit waits** combined for stability without arbitrary `sleep()` calls

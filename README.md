# 🧪 QA Automation Portfolio — Jayden Adenusi

[![Selenium Tests](https://img.shields.io/badge/Selenium-Python-brightgreen?logo=python)](./selenium-python)
[![Playwright](https://img.shields.io/badge/Playwright-JS-blue?logo=playwright)](./playwright-js)
[![BDD Cucumber](https://img.shields.io/badge/BDD-Cucumber-23D96C?logo=cucumber)](./bdd-cucumber)
[![Postman API](https://img.shields.io/badge/API-Postman-orange?logo=postman)](./postman-api)
[![JMeter](https://img.shields.io/badge/Performance-JMeter-red?logo=apachejmeter)](./jmeter-performance)

> **Software QA Tester | 7+ years experience | ISTQB Certified**
> Manual & API Testing · Automation Frameworks · CI/CD · Agile

---

## 👋 About This Portfolio

This repository demonstrates my hands-on QA engineering skills across five core testing disciplines. Each suite targets a different layer of the testing pyramid and uses real, runnable test code against publicly available APIs and web applications.

| Suite | Tools | What it tests |
|---|---|---|
| [Selenium (Python)](#1-selenium-python) | Selenium WebDriver, pytest, POM | Web UI — login, search, forms |
| [Playwright (JS)](#2-playwright-javascript) | Playwright, Node.js | Modern browser automation |
| [BDD / Cucumber](#3-bdd--cucumber) | Cucumber, Gherkin, Python behave | Behaviour-driven acceptance tests |
| [API Testing](#4-api-testing--postman) | Postman, Newman, REST Assured patterns | REST API validation |
| [Performance](#5-performance-testing--jmeter) | JMeter, CLI runner | Load & stress testing |

---

## 1. Selenium (Python)

**Framework:** pytest + Selenium WebDriver + Page Object Model (POM)
**Target:** [SauceDemo](https://www.saucedemo.com) — a demo e-commerce site

### What's covered
- Login: valid credentials, locked-out user, empty field validation
- Product catalogue: sorting, filtering, product detail navigation
- Shopping cart: add/remove items, cart badge count
- Checkout flow: full end-to-end purchase journey

### Run it
```bash
cd selenium-python
pip install -r requirements.txt
pytest tests/ -v --html=reports/report.html
```

📁 [View code →](./selenium-python)

---

## 2. Playwright (JavaScript)

**Framework:** Playwright Test + Node.js
**Target:** [Playwright demo site](https://playwright.dev) + [JSONPlaceholder](https://jsonplaceholder.typicode.com)

### What's covered
- Cross-browser tests (Chromium, Firefox, WebKit)
- Network interception and API mocking
- Screenshot on failure
- Accessibility snapshot testing

### Run it
```bash
cd playwright-js
npm install
npx playwright test --reporter=html
npx playwright show-report
```

📁 [View code →](./playwright-js)

---

## 3. BDD / Cucumber

**Framework:** Python `behave` + Gherkin feature files
**Target:** [ReqRes API](https://reqres.in) + UI scenarios

### What's covered
- Feature files written in plain English (Gherkin)
- Step definitions in Python
- Tagged scenarios: @smoke, @regression, @api
- Scenario outlines with data tables

### Run it
```bash
cd bdd-cucumber
pip install -r requirements.txt
behave features/ --tags=@smoke
behave features/ --format=json -o reports/results.json
```

📁 [View code →](./bdd-cucumber)

---

## 4. API Testing / Postman

**Tools:** Postman Collection + Newman CLI runner
**Target:** [ReqRes.in](https://reqres.in) — REST API

### What's covered
- GET, POST, PUT, DELETE request validation
- Status code assertions
- Response body schema validation
- Environment variables (dev / staging)
- Pre-request scripts and test chaining
- Newman HTML report generation

### Run it
```bash
cd postman-api
npm install -g newman newman-reporter-htmlextra
newman run collections/ReqRes_API_Tests.postman_collection.json \
  -e environments/dev.postman_environment.json \
  --reporters htmlextra \
  --reporter-htmlextra-export reports/api-report.html
```

📁 [View code →](./postman-api)

---

## 5. Performance Testing / JMeter

**Tools:** Apache JMeter + JMeter CLI (non-GUI mode)
**Target:** [ReqRes.in](https://reqres.in) API

### What's covered
- Load test: 50 concurrent users, 5-minute ramp-up
- Stress test: spike to 200 users
- Assertions: response time < 2000ms, error rate < 1%
- HTML dashboard report generation

### Run it
```bash
cd jmeter-performance
# Requires Apache JMeter installed: https://jmeter.apache.org/download_jmeter.cgi
jmeter -n -t plans/ReqRes_LoadTest.jmx \
  -l results/results.jtl \
  -e -o reports/dashboard
```

📁 [View code →](./jmeter-performance)

---

## 🗂 Repository Structure

```
qa-portfolio/
├── selenium-python/
│   ├── pages/              # Page Object Model classes
│   ├── tests/              # pytest test files
│   ├── conftest.py         # fixtures & WebDriver setup
│   └── requirements.txt
├── playwright-js/
│   ├── tests/              # Playwright test specs
│   ├── playwright.config.js
│   └── package.json
├── bdd-cucumber/
│   ├── features/           # Gherkin .feature files
│   │   └── steps/          # Python step definitions
│   └── requirements.txt
├── postman-api/
│   ├── collections/        # Postman collection JSON
│   └── environments/       # Postman environment JSON
├── jmeter-performance/
│   ├── plans/              # .jmx test plans
│   └── results/            # output (gitignored)
└── .github/
    └── workflows/
        └── ci.yml          # GitHub Actions CI pipeline
```

---

## ⚙️ CI/CD — GitHub Actions

All Selenium and Playwright tests run automatically on every push via GitHub Actions.

[![CI](https://github.com/jayden-adenusi/qa-portfolio/actions/workflows/ci.yml/badge.svg)](../../actions)

See [`.github/workflows/ci.yml`](./.github/workflows/ci.yml)

---

## 📋 Skills Demonstrated

| Skill | Evidence |
|---|---|
| Page Object Model | `selenium-python/pages/` |
| BDD / Gherkin | `bdd-cucumber/features/*.feature` |
| API assertions | `postman-api/collections/` |
| Performance testing | `jmeter-performance/plans/` |
| CI/CD integration | `.github/workflows/ci.yml` |
| Cross-browser testing | `playwright-js/playwright.config.js` |
| Test reporting | HTML reports across all suites |

---

## 📬 Contact

**Jayden Adenusi** — Software QA Tester
🔗 [LinkedIn](https://www.linkedin.com/in/jayden-adenusi-18224a230/)
📧 jaydenadenusi1@gmail.com

---

*ISTQB Certified Tester (CTFL) · ISTQB Agile Tester · Azure Fundamentals (AZ-900)*

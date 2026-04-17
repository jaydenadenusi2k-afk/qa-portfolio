# BDD / Cucumber — Behave Test Suite

**Framework:** Python `behave` + Gherkin feature files
**Target:** [ReqRes.in](https://reqres.in) REST API

## What this demonstrates

- Writing acceptance criteria in plain English using **Gherkin** syntax
- Step definitions that map natural language to Python `requests` calls
- Tagged scenarios (`@smoke`, `@regression`, `@api`) for selective execution
- Scenario outlines with data tables for parametrised tests
- Readable reports that non-technical stakeholders can understand

## Structure

```
bdd-cucumber/
├── features/
│   ├── user_management.feature     # Gherkin scenarios in plain English
│   └── steps/
│       └── user_management_steps.py  # Python step definitions
└── requirements.txt
```

## Setup & Run

```bash
pip install -r requirements.txt

# Run all scenarios
behave features/

# Run smoke tests only
behave features/ --tags=@smoke

# Run regression tests only
behave features/ --tags=@regression

# Run with JSON output for reporting
behave features/ --format=json -o reports/results.json

# Dry run — validate feature files without executing
behave features/ --dry-run
```

## Sample output

```
Feature: User management via REST API

  Scenario: Retrieve a list of users successfully  # features/user_management.feature:12
    Given the ReqRes API is available at "https://reqres.in"  ... passed
    When I send a GET request to "/api/users?page=1"           ... passed
    Then the response status code should be 200                ... passed
    And the response body should contain "data"                ... passed
    And the response should include at least 1 user            ... passed

1 feature passed, 0 failed, 0 skipped
7 scenarios passed, 0 failed, 0 skipped
```

# API Testing — Postman Collection

**Tools:** Postman + Newman CLI runner
**Target:** [ReqRes.in](https://reqres.in) REST API

## What this demonstrates

- Full CRUD API coverage: GET, POST, PUT, DELETE
- Status code assertions on every request
- Response body schema validation
- Response time performance assertions (< 2000ms)
- Environment variables for dev/staging switching
- Request chaining — auth token captured and reused
- Newman CLI for running collections in CI/CD pipelines

## Structure

```
postman-api/
├── collections/
│   └── ReqRes_API_Tests.postman_collection.json   # Full test collection
└── environments/
    └── dev.postman_environment.json               # Dev environment variables
```

## Run in Postman (GUI)

1. Open Postman
2. Click **Import** → select `collections/ReqRes_API_Tests.postman_collection.json`
3. Import `environments/dev.postman_environment.json` and select it
4. Click **Run collection**

## Run via Newman (CLI / CI)

```bash
# Install Newman
npm install -g newman newman-reporter-htmlextra

# Run with HTML report
newman run collections/ReqRes_API_Tests.postman_collection.json \
  -e environments/dev.postman_environment.json \
  --reporters cli,htmlextra \
  --reporter-htmlextra-export reports/api-report.html

# Run with JUnit XML for CI integration
newman run collections/ReqRes_API_Tests.postman_collection.json \
  -e environments/dev.postman_environment.json \
  --reporters cli,junit \
  --reporter-junit-export reports/results.xml
```

## Test coverage

| Endpoint | Method | Tests |
|---|---|---|
| `/api/users?page=1` | GET | Status 200, response time, schema, email format |
| `/api/users/2` | GET | Status 200, correct user ID, email format |
| `/api/users/9999` | GET | Status 404, empty body |
| `/api/users` | POST | Status 201, id present, createdAt present, payload echo |
| `/api/users/2` | PUT | Status 200, updatedAt present, updated values |
| `/api/users/2` | DELETE | Status 204, empty body |
| `/api/login` | POST | Status 200, token captured to environment |
| `/api/login` (missing password) | POST | Status 400, error message |

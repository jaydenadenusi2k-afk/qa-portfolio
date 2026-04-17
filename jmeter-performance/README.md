# Performance Testing — JMeter

**Tool:** Apache JMeter 5.6+
**Target:** [ReqRes.in](https://reqres.in) REST API

## What this demonstrates

- Load test: 50 concurrent virtual users with 5-minute ramp-up
- Response time assertions: all requests must complete within 2000ms
- Status code assertions on every sampler
- Response body content assertions
- Think time simulation between requests (realistic user behaviour)
- Non-GUI (headless) execution for CI/CD pipelines
- HTML dashboard report generation

## Structure

```
jmeter-performance/
├── plans/
│   └── ReqRes_LoadTest.jmx    # JMeter test plan
└── results/                   # Generated output (gitignored)
```

## Prerequisites

Download Apache JMeter from: https://jmeter.apache.org/download_jmeter.cgi

```bash
# macOS (Homebrew)
brew install jmeter

# Verify installation
jmeter --version
```

## Run the test plan

```bash
cd jmeter-performance

# Non-GUI mode — recommended for CI and large tests
jmeter -n \
  -t plans/ReqRes_LoadTest.jmx \
  -l results/results.jtl \
  -e -o reports/dashboard

# Open the HTML dashboard
open reports/dashboard/index.html   # macOS
xdg-open reports/dashboard/index.html  # Linux
```

## What the test plan covers

| Scenario | Virtual Users | Ramp-up | Loops | Assertions |
|---|---|---|---|---|
| Load test | 50 | 300s (5 min) | 10 | Response time < 2000ms, Status 200/201 |

### Samplers included

- `GET /api/users?page=1` — list users, assert 200 + "data" in body
- `POST /api/users` — create user, assert 201 + response time

### Key thresholds

| Metric | Threshold |
|---|---|
| Response time (all requests) | < 2000ms |
| Error rate | < 1% |
| Throughput | Monitored — reported in dashboard |

## Reading the HTML dashboard

The generated dashboard at `reports/dashboard/index.html` includes:

- **Statistics table** — min/avg/max response times, error %, throughput
- **Response time over time** — spot degradation as load increases
- **Active threads over time** — visualise the ramp-up
- **Errors** — full list of any failed assertions

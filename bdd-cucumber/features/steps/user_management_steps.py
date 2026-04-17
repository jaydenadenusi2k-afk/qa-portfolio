"""
Step definitions for user_management.feature
Maps Gherkin steps to Python requests calls and assertions.
"""
import requests
from behave import given, when, then


# ── State shared across steps via context ──────────────────────────────────────

@given('the ReqRes API is available at "{base_url}"')
def step_set_base_url(context, base_url):
    context.base_url = base_url
    context.response = None


@when('I send a GET request to "{endpoint}"')
def step_send_get(context, endpoint):
    context.response = requests.get(context.base_url + endpoint, timeout=10)


@when('I send a POST request to "{endpoint}" with')
def step_send_post(context, endpoint):
    """Reads data from the Gherkin table in the feature file."""
    row = context.table[0]
    payload = {heading: row[heading] for heading in context.table.headings}
    context.response = requests.post(
        context.base_url + endpoint,
        json=payload,
        timeout=10
    )


@when('I send a PUT request to "{endpoint}" with')
def step_send_put(context, endpoint):
    row = context.table[0]
    payload = {heading: row[heading] for heading in context.table.headings}
    context.response = requests.put(
        context.base_url + endpoint,
        json=payload,
        timeout=10
    )


@when('I send a DELETE request to "{endpoint}"')
def step_send_delete(context, endpoint):
    context.response = requests.delete(context.base_url + endpoint, timeout=10)


@when('I attempt to login with email "{email}" and password "{password}"')
def step_login(context, email, password):
    context.response = requests.post(
        context.base_url + "/api/login",
        json={"email": email, "password": password},
        timeout=10
    )


# ── Assertion steps ─────────────────────────────────────────────────────────────

@then('the response status code should be {expected_code:d}')
def step_check_status(context, expected_code):
    actual = context.response.status_code
    assert actual == expected_code, (
        f"Expected status {expected_code} but got {actual}. "
        f"Body: {context.response.text}"
    )


@then('the response body should contain "{key}"')
def step_check_body_contains_key(context, key):
    body = context.response.json()
    assert key in body, f"Expected key '{key}' in response body. Got: {body}"


@then('the response should include at least {min_count:d} user')
def step_check_min_users(context, min_count):
    body = context.response.json()
    assert "data" in body, "Response body has no 'data' key"
    assert len(body["data"]) >= min_count, (
        f"Expected at least {min_count} user(s), got {len(body['data'])}"
    )


@then('the user id in the response should be {expected_id:d}')
def step_check_user_id(context, expected_id):
    body = context.response.json()
    actual_id = body.get("data", {}).get("id")
    assert actual_id == expected_id, (
        f"Expected user id {expected_id}, got {actual_id}"
    )

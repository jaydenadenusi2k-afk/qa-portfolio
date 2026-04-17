# User Management API — BDD Feature File
# Written in Gherkin so business stakeholders can read and validate requirements

Feature: User management via REST API
  As a QA engineer validating the ReqRes API
  I want to verify that user CRUD operations work correctly
  So that I can ensure the API meets the agreed contract

  Background:
    Given the ReqRes API is available at "https://reqres.in"

  @smoke @api
  Scenario: Retrieve a list of users successfully
    When I send a GET request to "/api/users?page=1"
    Then the response status code should be 200
    And the response body should contain "data"
    And the response should include at least 1 user

  @smoke @api
  Scenario: Create a new user with valid details
    When I send a POST request to "/api/users" with:
      | name | job          |
      | Jayden Adenusi | QA Engineer |
    Then the response status code should be 201
    And the response body should contain "id"
    And the response body should contain "createdAt"

  @regression @api
  Scenario: Retrieve a single user by ID
    When I send a GET request to "/api/users/2"
    Then the response status code should be 200
    And the response body should contain "email"
    And the user id in the response should be 2

  @regression @api
  Scenario: Request a non-existent user returns 404
    When I send a GET request to "/api/users/9999"
    Then the response status code should be 404

  @regression @api
  Scenario: Update a user with PUT request
    When I send a PUT request to "/api/users/2" with:
      | name | job              |
      | Jayden Updated | Senior QA Tester |
    Then the response status code should be 200
    And the response body should contain "updatedAt"

  @regression @api
  Scenario: Delete a user returns 204
    When I send a DELETE request to "/api/users/2"
    Then the response status code should be 204

  @regression @api
  Scenario Outline: Login with different credentials
    When I attempt to login with email "<email>" and password "<password>"
    Then the response status code should be <status>

    Examples:
      | email                    | password   | status |
      | eve.holt@reqres.in       | cityslicka | 200    |
      | invalid@example.com      | wrongpass  | 400    |

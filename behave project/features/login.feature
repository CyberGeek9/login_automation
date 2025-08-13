Feature: login funtionality
  Scenario: successful login
    Given i am on the login page
    When i entered the valid username and password
    And click on the submit button
    Then i should be redirected to the dashboard

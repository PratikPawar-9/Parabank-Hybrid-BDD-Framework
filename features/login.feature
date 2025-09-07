Feature: Login Parabank
  Scenario: Login and validating the title of Parabank
    Given User is on Parabank Login Page
    When User enter valid username and password
    And Clicks on Login button
    Then User should redirected to Login Page
Feature: Login to ParaBank

  @smoke @login
  Scenario: Successful login with valid credentials
    Given I am on the Parabank home page
    When I log in with username "john" and password "demo"
    Then I should see the Accounts Overview page

Feature: zen portal Login and Logout

  @signin
  Scenario: Successful Login with valid credentials
    Given user launches the zen portal
    When user enters valid username and password
    And user clicks login button
    Then user should be redirected to the dashboard page
    And user logs out successfully

  @invalid_signin
    Scenario: Unsuccessful Login with wrong password
      Given user launches the zen portal
      When user enters invalid username and password
      Then  error message should be displayed


  @input_fields
      Scenario:Validate username and password fields
        Given user launches the zen portal
        Then username and password fields should be visible

  @button
      Scenario:Validate Submit button
        Given user launches the zen portal
        Then login button should be enabled

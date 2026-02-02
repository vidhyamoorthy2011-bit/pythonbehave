from behave import given, when, then
from pages.login_page import LoginPage
import allure

@given("user launches the zen portal")
def step_launch_portal(context):
    context.driver.get("https://v2.zenclass.in/login")
    context.login_page = LoginPage(context.driver)

@when("user enters valid username and password")
def step_valid_login(context):
    context.login_page.enter_email("vidhyamoorthy2011@gmail.com")
    context.login_page.enter_password("Vidhya@1990")
    context.login_page.click_login()

@when("user enters invalid username and password")
def step_invalid_login(context):
    context.login_page.enter_email("abcd@gmail.com")
    context.login_page.enter_password("password")
    context.login_page.click_login()

@when("user clicks login button")
def step_login(context):
    context.login_page.click_login()

@then("user should be redirected to the dashboard page")
def step_valid_dashboard(context):
    context.login_page.wait_for_dashboard()

@then("user logs out successfully")
def user_logs_out_successfully(context):
    context.login_page.wait_for_dashboard()
    context.login_page.logout()

@then("error message should be displayed")
def verify_error_message(context):

    assert context.login_page.is_still_on_login_page(), "user was redirected despite invalid credentials"

@then("username and password fields should be visible")
def verify_username_password_fields(context):

    assert context.login_page.are_username_password_visible(), "username and password fields is not visible"

@then("login button should be enabled")
def verify_login_button(context):

    assert context.login_page.is_login_button_enabled(), "login button was not enabled"










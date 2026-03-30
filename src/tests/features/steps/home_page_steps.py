from behave import given, when, then
from src.tests.pages.home_page import HomePage
from src.framework.config import Config
import time

@given("I am on the Parabank home page")
def step_open_home(context):
    context.home_page = HomePage(
        driver=context.driver,
        locator_resolver=context.locator_resolver,
        platform=context.platform,
        environment=context.environment
    )
    context.home_page.open(Config.BASE_URL)

@when('I log in with username "{username}" and password "{password}"')
def step_login(context, username, password):
    context.home_page.enter_username("john")
    context.home_page.enter_password("demo")
    context.home_page.click_login()

@then('I should see the Customer Login header')
def step_verify_customer_login_header_presence(context):
    assert context.home_page.wait_for_visible("customer_login_header"), "Customer Login header is not visible"
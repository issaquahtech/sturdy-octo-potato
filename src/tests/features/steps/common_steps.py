from behave import given, then
from src.tests.pages.home_page import HomePage

@given("I am on thcxcxzce home page")
def step_impl(context):
    context.home_page = HomePage(context.driver)

@then('the page title sxczxcxzhould be "{expected_title}"')
def step_impl(context, expected_title):
    actual_title = context.home_page.get_title()
    assert actual_title == expected_title
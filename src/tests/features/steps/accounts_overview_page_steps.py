from behave import then
from src.tests.pages.accounts_overview_page import AccountsOverviewPage

@then("I should see the Accounts Overview page")
def step_see_accounts_overview(context):
    page = AccountsOverviewPage(
        driver=context.driver,
        locator_resolver=context.locator_resolver,
        platform=context.platform,
        environment=context.environment
    )
    page.wait_for_overview_header()

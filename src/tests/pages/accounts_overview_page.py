from src.framework.base_page import BasePage

class AccountsOverviewPage(BasePage):

    def __init__(self, driver, locator_resolver, platform, environment):
        super().__init__(driver, locator_resolver, platform, environment)

    def is_loaded(self):
        self.find("accounts_overview_title")
        return True
    
    def wait_for_overview_header(self):
        return self.wait_for_visible("accounts_overview_title")
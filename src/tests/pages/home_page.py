from src.framework.base_page import BasePage

class HomePage(BasePage):

    def __init__(self, driver, locator_resolver, platform, environment):
        super().__init__(driver, locator_resolver, platform, environment)

    def open(self, base_url):
        self.driver.get(base_url)

    def enter_username(self, username):
        self.wait_for_visible("login_username")
        self.type("login_username", username)

    def enter_password(self, password):
        self.wait_for_visible("login_password")
        self.type("login_password", password)

    def click_login(self):
        self.wait_for_visible("login_button")
        self.click("login_button")

    def is_customer_login_header_visible(self):
        return self.is_visible("customer_login_header")

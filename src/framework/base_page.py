from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    """
    BasePage is the foundation for all Page Objects in the UI automation framework.

    It provides:
      - A unified way to resolve logical locator IDs into Selenium locators
      - Common interaction helpers (click, type, wait_for_visible, etc.)
      - Access to platform/environment so locators can vary dynamically
      - A consistent driver + wait model for all pages

    Page Objects should inherit from this class and use logical locator IDs
    instead of hard-coded Selenium locators.
    """

    def __init__(self, driver, locator_resolver, platform, environment, timeout=10):
        """
        Constructor for BasePage.

        Parameters:
            driver (WebDriver):
                The Selenium WebDriver instance for this scenario.
                Created by the driver factory in before_scenario().

            locator_resolver (LocatorResolver):
                The component responsible for converting logical locator IDs
                (e.g., "login_button") into concrete Selenium locators.

            platform (str):
                The active platform for this test run (e.g., "web", "android", "ios").
                Passed in at runtime, NOT hard-coded in feature files.

            environment (str):
                The active environment (e.g., "test", "staging", "prod").
                Also passed in at runtime.

            timeout (int):
                Default timeout for WebDriverWait operations.
        """
        self.driver = driver
        self.locator_resolver = locator_resolver
        self.platform = platform
        self.environment = environment

        # Standard Selenium wait object used by all interaction helpers.
        self.wait = WebDriverWait(driver, timeout)

    # ----------------------------------------------------------------------
    # Navigation
    # ----------------------------------------------------------------------

    def open(self, url):
        """
        Navigate the browser to the given URL.
        Page objects typically call this with context.config.base_url.
        """
        self.driver.get(url)

    # ----------------------------------------------------------------------
    # Locator Resolution
    # ----------------------------------------------------------------------

    def _resolve(self, locator_id):
        """
        Convert a logical locator ID into a Selenium (By, value) tuple.

        Example:
            "login_button" → (By.XPATH, "//input[@value='Log In']")

        The locator resolver:
            - Looks up the locator in the repository
            - Selects the correct variant for the current platform/environment
            - Applies fallback logic if needed
            - Returns a Locator object with a .to_selenium() method
        """
        locator = self.locator_resolver.resolve(
            locator_id,
            platform=self.platform,
            environment=self.environment,
        )

        # Convert the resolved locator into Selenium's (By, value) format.
        by, value = locator.to_selenium()
        return by, value

    # ----------------------------------------------------------------------
    # Element Lookup Helpers
    # ----------------------------------------------------------------------

    def find(self, locator_id):
        """
        Find an element immediately (no waiting).
        Use this only when you know the element is already present.
        """
        by, value = self._resolve(locator_id)
        return self.driver.find_element(by, value)

    def wait_for_visible(self, locator_id):
        """
        Wait until the element is visible on the page.
        This is the preferred way to interact with elements because it
        handles timing issues and reduces flakiness.
        """
        by, value = self._resolve(locator_id)
        return self.wait.until(EC.visibility_of_element_located((by, value)))

    # ----------------------------------------------------------------------
    # Interaction Helpers
    # ----------------------------------------------------------------------

    def click(self, locator_id):
        """
        Wait for the element to be visible, then click it.
        This ensures the element is interactable before clicking.
        """
        self.wait_for_visible(locator_id).click()

    def type(self, locator_id, text):
        """
        Wait for the element to be visible, clear any existing text,
        and type the provided value.
        """
        element = self.wait_for_visible(locator_id)
        element.clear()
        element.send_keys(text)

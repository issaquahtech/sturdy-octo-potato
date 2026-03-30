from selenium.webdriver.common.by import By

# ------------------------------------------------------------------------------
# Locator
# ------------------------------------------------------------------------------
# The Locator class represents a single, concrete locator that Selenium can use.
#
# The LocatorResolver selects the correct rule from the JSON repository and
# constructs a Locator(strategy, value) instance.
#
# This class is responsible for converting that strategy/value pair into the
# (By, value) tuple that Selenium expects.
#
# Example:
#     Locator(strategy="xpath", value="//input[@name='username']")
#     → .to_selenium()
#     → (By.XPATH, "//input[@name='username']")
#
# This class is intentionally small and focused.
# It is the final step in the locator resolution pipeline.
# ------------------------------------------------------------------------------

class Locator:
    """
    Represents a resolved locator that Selenium can use.

    Attributes:
        strategy (str): The locator strategy (e.g., "xpath", "css", "id").
        value (str): The locator value (e.g., "//input[@name='username']").
    """

    def __init__(self, strategy: str, value: str):
        """
        Initialize a Locator.

        Parameters:
            strategy (str):
                The locator strategy, such as:
                    - "xpath"
                    - "css"
                    - "id"
                    - "name"
                    - "link_text"
                    - "partial_link_text"
                    - "tag_name"
                    - "class_name"

            value (str):
                The locator value, such as:
                    - "//input[@name='username']"
                    - "#login-button"
                    - "usernameField"
        """
        self.strategy = strategy.lower()
        self.value = value

    # ------------------------------------------------------------------
    # Conversion to Selenium
    # ------------------------------------------------------------------

    def to_selenium(self):
        """
        Convert this Locator into a Selenium (By, value) tuple.

        Returns:
            (By, str): A tuple that Selenium WebDriver can use.

        Raises:
            ValueError: If the locator strategy is unsupported.

        Notes:
            This method is intentionally explicit so that:
                - New engineers can easily understand the mapping
                - You can extend it later for Appium strategies
                - You can add custom strategies if needed
        """
        if self.strategy == "xpath":
            return By.XPATH, self.value

        if self.strategy == "css":
            return By.CSS_SELECTOR, self.value

        if self.strategy == "id":
            return By.ID, self.value

        if self.strategy == "name":
            return By.NAME, self.value

        if self.strategy == "link_text":
            return By.LINK_TEXT, self.value

        if self.strategy == "partial_link_text":
            return By.PARTIAL_LINK_TEXT, self.value

        if self.strategy == "tag_name":
            return By.TAG_NAME, self.value

        if self.strategy == "class_name":
            return By.CLASS_NAME, self.value

        # Future extension for Appium:
        # if self.strategy == "accessibility_id":
        #     return MobileBy.ACCESSIBILITY_ID, self.value

        raise ValueError(f"Unsupported locator strategy: {self.strategy}")

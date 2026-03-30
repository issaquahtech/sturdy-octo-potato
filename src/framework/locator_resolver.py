import json
from typing import Any, Dict, List, Optional
from src.framework.locator import Locator

# ------------------------------------------------------------------------------
# LocatorResolver
# ------------------------------------------------------------------------------
# The LocatorResolver is responsible for:
#
#   - Loading the locator repository (JSON)
#   - Looking up a locator ID (e.g., "login_button")
#   - Evaluating all rules associated with that locator
#   - Selecting the rule that matches the current platform + environment
#   - Returning a concrete Locator(strategy, value)
#
# This enables:
#   - Multi-platform locators (web, android, ios, desktop, etc.)
#   - Multi-environment locators (dev, test, qa, stage, prod)
#   - Wildcard rules ("*")
#   - Fallback rules
#   - Clean, compact JSON without deep nesting
#
# This is the heart of your dynamic locator system.
# ------------------------------------------------------------------------------

class LocatorResolver:
    """
    Resolves logical locator IDs into concrete Selenium locators based on
    platform and environment.

    The locator repository uses a rule-based format:

        "login_button": [
            {
                "platform": ["web", "android"],
                "environment": ["dev", "test"],
                "xpath": "//input[@value='Log In']"
            },
            {
                "platform": ["*"],
                "environment": ["*"],
                "css": "input.login"
            }
        ]

    The resolver:
        - Iterates through each rule
        - Checks if the rule matches the active platform/environment
        - Returns the first matching rule
        - Converts it into a Locator(strategy, value)
    """

    def __init__(self, locator_data: Dict[str, Any]):
        """
        Initialize the resolver with the loaded locator JSON.

        Parameters:
            locator_data (dict):
                The parsed JSON dictionary containing all locator rules.
        """
        self.locator_data = locator_data

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def resolve(self, locator_id: str, platform: str, environment: str) -> Locator:
        """
        Resolve a logical locator ID into a concrete Locator object.

        Parameters:
            locator_id (str):
                The logical name of the locator (e.g., "login_button").

            platform (str):
                The active platform (e.g., "web", "android", "ios").

            environment (str):
                The active environment (e.g., "dev", "test", "stage").

        Returns:
            Locator: A concrete locator object ready for Selenium.

        Raises:
            KeyError: If the locator ID does not exist.
            ValueError: If no rule matches the platform/environment.
        """
        if locator_id not in self.locator_data:
            raise KeyError(f"Locator ID not found: {locator_id}")

        rules = self.locator_data[locator_id]

        # Ensure rules are always a list
        if not isinstance(rules, list):
            raise ValueError(f"Locator '{locator_id}' must contain a list of rules.")

        # Try to find a matching rule
        for rule in rules:
            # 🔹 DEBUG: see what we're evaluating
            print("---- DEBUG LOCATOR RESOLUTION ----")
            print("Locator ID:", locator_id)
            print("Platform:", platform, "Environment:", environment)
            print("Evaluating Rule:", rule)
            print("----------------------------------")
            if self._rule_matches(rule, platform, environment):
                return self._rule_to_locator(rule)

        # No matching rule found
        raise ValueError(
            f"No locator rule matched for '{locator_id}' "
            f"(platform={platform}, environment={environment})"
        )

    # ------------------------------------------------------------------
    # Internal Helpers
    # ------------------------------------------------------------------

    def _rule_matches(self, rule: Dict[str, Any], platform: str, environment: str) -> bool:
        """
        Determine whether a rule applies to the given platform/environment.

        Supports:
            - Lists of platforms/environments
            - Wildcards ("*")
        """
        platforms = rule.get("platform", ["*"])
        environments = rule.get("environment", ["*"])

        platform_match = "*" in platforms or platform in platforms
        environment_match = "*" in environments or environment in environments

        return platform_match and environment_match

    def _rule_to_locator(self, rule: Dict[str, Any]) -> Locator:
        """
        Convert a rule dictionary into a Locator(strategy, value).

        A rule may contain:
            - xpath
            - css
            - id
            - name
            - etc.

        The resolver selects the first known strategy.
        """
        # Known locator strategies in priority order
        strategies = ["xpath", "css", "id", "name", "link_text", "partial_link_text"]

        for strategy in strategies:
            if strategy in rule:
                return Locator(strategy=strategy, value=rule[strategy])

        raise ValueError(f"Rule does not contain a valid locator strategy: {rule}")

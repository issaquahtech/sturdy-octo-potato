import os
import sys
import logging

from src.framework.driver_factory import create_driver
from src.framework.config import Config
from src.framework.locator_loader import load_locators
from src.framework.locator_resolver import LocatorResolver

# Ensure project root is importable
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

def before_all(context):
    # Load locators once for the entire test run
    locator_root = "src/tests/resources/locators"
    locator_data = load_locators(locator_root)
    context.locator_resolver = LocatorResolver(locator_data)

def before_scenario(context, scenario):
    # Read platform/environment from Behave -D flags
    context.platform = context.config.userdata.get("platform", "web")
    context.environment = context.config.userdata.get("environment", "test")

    # Create driver
    context.driver = create_driver()

def after_scenario(context, scenario):
    if hasattr(context, "driver") and context.driver:
        context.driver.quit()
        context.driver = None

logging.basicConfig(
    filename="behave.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

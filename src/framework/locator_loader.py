import json
import os

def load_locators(locator_root_path: str) -> dict:
    """
    Load all JSON locator files from the given directory and merge them
    into a single dictionary.

    This function:
        - Walks the locator directory
        - Loads every .json file
        - Merges all locator definitions into one dictionary
        - Returns that dictionary for use by LocatorResolver

    Parameters:
        locator_root_path (str):
            The path to the folder containing all locator JSON files.
            Example: "src/tests/resources/locators"

    Returns:
        dict:
            A merged dictionary of all locator definitions.
    """
    locator_data = {}

    for filename in os.listdir(locator_root_path):
        if filename.endswith(".json"):
            full_path = os.path.join(locator_root_path, filename)

            with open(full_path, "r") as f:
                data = json.load(f)

                # Merge this file's locators into the global dictionary
                locator_data.update(data)

    return locator_data

from appium import webdriver
from appium.options.android import UiAutomator2Options

def main():
    options = UiAutomator2Options().load_capabilities({
        "platformName": "Android",
        "deviceName": "AndroidDevice",
        "automationName": "UiAutomator2",
        "appPackage": "com.android.settings",
        "appActivity": ".Settings",
        "noReset": True
    })

    driver = webdriver.Remote(
        "http://127.0.0.1:4723",
        options=options
    )

    input("Settings app should be open. Press Enter to quit...")

    driver.quit()

if __name__ == "__main__":
    main()

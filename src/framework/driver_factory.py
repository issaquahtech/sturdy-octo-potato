from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from webdriver_manager.chrome import ChromeDriverManager
from .config import Config

def create_driver():
    if Config.RUN_REMOTE:
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        return webdriver.Remote(
            command_executor=Config.GRID_URL,
            options=options
        )
    else:
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        service = ChromeService(ChromeDriverManager().install())
        return webdriver.Chrome(service=service, options=options)
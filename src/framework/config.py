import os

class Config:
    BROWSER = os.getenv("BROWSER", "chrome")
    RUN_REMOTE = os.getenv("RUN_REMOTE", "false").lower() == "true"
    GRID_URL = os.getenv("GRID_URL", "http://localhost:4444/wd/hub")
    BASE_URL = os.getenv("BASE_URL", "https://parabank.parasoft.com/parabank/index.htm")
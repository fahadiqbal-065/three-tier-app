import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

APP_URL = os.environ.get("APP_URL", "http://localhost")


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(10)
    yield drv
    drv.quit()


@pytest.fixture
def app_url():
    return APP_URL

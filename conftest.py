import os
import pytest
from selenium import webdriver

def create_browser():
    options = webdriver.ChromeOptions()
    if os.getenv("CHROME_BIN"):
        options.binary_location = os.environ["CHROME_BIN"]
        options.add_argument("--headless")
        options.add_argument("--disable-dev-shm-usage")
        if os.getenv("HTTPS_PROXY"):
            options.add_argument("--proxy-server=" + os.environ["HTTPS_PROXY"])
        options.accept_insecure_certs = os.getenv("UI_TEST_PROXY_CERT") == "1"
    return webdriver.Chrome(options=options)


@pytest.fixture(scope="function")
def driver():
    browser = create_browser()
    try:
        browser.maximize_window()
        browser.set_page_load_timeout(45)
        yield browser
    finally:
        browser.quit()

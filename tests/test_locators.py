from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage as Login
import pytest
import allure

URL = "https://the-internet.herokuapp.com/dynamic_loading/1"
FINISH = (By.CSS_SELECTOR, "#finish h4")

@pytest.mark.smoke
def test_login_page_elements(driver):
    driver.get(Login.url)

    try:
        for field in (
            Login.username,
            Login.password,
            Login.submit
        ):
            assert driver.find_element(
                *field
            ).is_displayed(), field

        button = driver.find_element(*Login.submit)

        assert button == driver.find_element(*Login.label)

    except Exception:
        allure.attach(
            driver.get_screenshot_as_png(),
            name="failure-screenshot",
            attachment_type=allure.attachment_type.PNG
        )
        raise

@pytest.mark.smoke
def test_dynamic_loading(driver):
    driver.get(URL)
    driver.find_element(By.CSS_SELECTOR, "#start button").click()
    message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(FINISH), "Скрыт #finish h4"
    )
    assert message.text == "Hello World!"

@pytest.mark.regression
def test_implicit(driver):
    driver.implicitly_wait(3)
    driver.get(URL)
    driver.find_element(By.CSS_SELECTOR, "#start button").click()
    node = driver.find_element(*FINISH)
    assert node.get_property("textContent").strip() == "Hello World!"

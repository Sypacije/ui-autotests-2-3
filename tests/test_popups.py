from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest

BASE = "https://the-internet.herokuapp.com"

@pytest.mark.smoke
def test_alert(driver):
    driver.get(BASE + "/javascript_alerts")
    driver.find_element(
        By.XPATH, "//button[text()='Click for JS Alert']"
    ).click()
    WebDriverWait(driver, 5).until(EC.alert_is_present())
    alert = driver.switch_to.alert
    assert alert.text == "I am a JS Alert"
    alert.accept()
    result = driver.find_element(By.ID, "result")
    assert result.text == "You successfully clicked an alert"

@pytest.mark.regression
def test_window(driver):
    driver.get(BASE + "/windows")
    original_window = driver.current_window_handle
    before = set(driver.window_handles)
    driver.find_element(By.LINK_TEXT, "Click Here").click()
    added = WebDriverWait(driver, 10).until(
        lambda d: set(d.window_handles) - before)
    assert len(added) == 1
    driver.switch_to.window(added.pop())
    try:
        assert driver.find_element(By.TAG_NAME, "h3").text == "New Window"
    finally:
        driver.close()
        driver.switch_to.window(original_window)
    assert driver.current_window_handle == original_window
    assert set(driver.window_handles) == before

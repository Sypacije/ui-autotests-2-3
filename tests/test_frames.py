from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest

@pytest.mark.regression
def test_editor(driver):
    driver.get("https://the-internet.herokuapp.com/iframe")
    wait = WebDriverWait(driver, 25)
    frame = wait.until(EC.presence_of_element_located(
        (By.ID, "mce_0_ifr")))
    driver.switch_to.frame(frame)
    try:
        editor = wait.until(EC.visibility_of_element_located(
            (By.ID, "tinymce")))
        wait.until(lambda d: editor.get_property("isContentEditable"),
                   "Редактор недоступен для ввода")
        editor.click()
        editor.send_keys(Keys.CONTROL, "a")
        editor.send_keys(Keys.BACKSPACE)
        editor.send_keys("UI automation test")
        wait.until(lambda d: editor.text == "UI automation test",
                   "Текст редактора не обновился")
        assert editor.text == "UI automation test"
    finally:
        driver.switch_to.default_content()
        assert driver.find_element(By.TAG_NAME, "h3").is_displayed()

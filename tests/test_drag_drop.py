from selenium.webdriver import ActionChains
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

@pytest.mark.regression
def test_drag_drop(driver):
    driver.get("https://the-internet.herokuapp.com/drag_and_drop")
    def columns():
        return [driver.find_element(By.ID, "column-" + name)
                for name in ("a", "b")]
    def labels():
        return [item.text for item in columns()]
    source, target = columns()
    assert labels() == ["A", "B"]
    ActionChains(driver).drag_and_drop(source, target).perform()
    WebDriverWait(driver, 5).until(
        lambda d: labels() == ["B", "A"], "Блоки не поменялись")
    assert labels() == ["B", "A"]

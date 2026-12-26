import time
from conftest import create_browser
from tests.test_locators import URL, FINISH, Login, By, EC, WebDriverWait
from selenium.common.exceptions import NoSuchElementException

d = create_browser()
try:
    for mode in ("sleep", "explicit", "presence"):
        for i in range(1 if mode == "presence" else 3):
            d.get(URL)
            d.find_element(By.CSS_SELECTOR, "#start button").click()
            t = time.monotonic()
            if mode == "sleep":
                time.sleep(1)
                msg = d.find_element(*FINISH)
            else:
                condition = (EC.visibility_of_element_located
                             if mode == "explicit"
                             else EC.presence_of_element_located)
                msg = WebDriverWait(d, 10).until(condition(FINISH))
            print(mode, i+1, msg.is_displayed(), repr(msg.text),
                  round(time.monotonic()-t, 2), flush=True)
    d.get(Login.url)
    try:
        d.find_element(By.ID, "username_wrong")
    except NoSuchElementException as e:
        print(type(e).__name__, e.msg)
    assert d.find_element(*Login.username).is_displayed()
finally:
    d.quit()

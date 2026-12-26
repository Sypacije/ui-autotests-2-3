from selenium.webdriver.common.by import By

class LoginPage:
    url = "https://the-internet.herokuapp.com/login"
    username = (By.ID, "username_wrong")
    password = (By.ID, "password")
    submit = (By.CSS_SELECTOR, "button[type='submit']")
    label = (By.XPATH, "//button[normalize-space()='Login']")

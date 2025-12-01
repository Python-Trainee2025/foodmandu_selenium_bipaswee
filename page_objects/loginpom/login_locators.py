from selenium.webdriver.common.by import By

class LoginLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@type='email' or @name='Email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password' or @name='Password']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Login']")

    ERROR_MESSAGE = (By.XPATH, "//p[contains(@class,'page-notifications--error')]")

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from page_objects.loginpom.login_props import LoginPageProperties


class LoginPage(LoginPageProperties):
    def __init__(self, driver):
        self.driver = driver

    def login(self,username,password):

        self.driver.find_element(*LoginPageProperties.EMAIL_INPUT).send_keys(username)

        self.driver.find_element(*LoginPageProperties.PASSWORD_INPUT).send_keys(password)
    def login_button(self):
        self.driver.find_element(*LoginPageProperties.LOGIN_BUTTON).click()

    def get_error_message(self):
        element = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        )
        return element.text.strip()
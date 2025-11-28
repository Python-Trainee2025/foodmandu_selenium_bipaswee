from page_objects.loginpom.login_locators import LoginLocators

class LoginPageProperties(LoginLocators):
    def __init__(self):
        self.driver = None

    @property

    def username(self):
        return self.driver.find_element(*LoginLocators.EMAIL_INPUT)

    def password(self):
        return self.driver.find_element(*LoginLocators.PASSWORD_INPUT)

    def login(self):
        return self.driver.find_element(*LoginLocators.LOGIN_BUTTON)
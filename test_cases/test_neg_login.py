import logging
import time
from page_objects.homepom.home_page import HomePage
from page_objects.loginpom.login_page import LoginPage
from setup.basetest import BaseTest

class TestNegLogin(BaseTest):
    def test_invalid_password(self):
        self.open_login_page()
        homes = HomePage(self.driver)
        homes.home_login()
        login = LoginPage(self.driver)
        login.login('loginproject03@gmail.com', 'wrongpassword')
        time.sleep(3)
        login.login_button()
        time.sleep(3)
        error = login.get_error_message()
        assert "Incorrect" in error or "invalid" in error.lower()
        logging.info("Login Tested With Invalid Password")

    def test_invalid_email(self):
        self.open_login_page()
        homes = HomePage(self.driver)
        homes.home_login()

        login = LoginPage(self.driver)
        login.login('wrong@email.com', 'wrongpassword')
        time.sleep(3)
        login.login_button()
        time.sleep(3)

        error = login.get_error_message()
        assert "invalid login attempt" in error.lower()
        logging.info("Login Tested With Invalid Email")





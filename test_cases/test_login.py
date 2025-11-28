import time
from page_objects.homepom.home_page import HomePage
from page_objects.loginpom.login_page import LoginPage
from setup.basetest import BaseTest

class TestLogin(BaseTest):
    def test_login(self):
        self.driver.get("https://foodmandu.com/")
        time.sleep(3)
        print("Page Title: ", self.driver.title)

        # home page
        homes = HomePage(self.driver)
        homes.home_login()

        # login
        login = LoginPage(self.driver)
        login.login('loginproject03@gmail.com', 'foodmanduproject')
        login.login_button()
        print("Login Successful")




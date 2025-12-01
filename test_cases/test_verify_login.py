import time
from page_objects.homepom.home_page import HomePage
from page_objects.loginpom.login_page import LoginPage
from setup.basetest import BaseTest

class TestLogin(BaseTest):
    def test_verify_login(self):
        self.login_foodmandu()
        homes = HomePage(self.driver)

        # verify login success
        assert homes.is_profile_visible(), "Login failed — Profile icon not found"
        print("Login Successful & Verified")



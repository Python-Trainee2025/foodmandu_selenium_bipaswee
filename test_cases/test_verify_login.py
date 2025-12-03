import logging
import time

from page_objects.homepom.home_page import HomePage
from setup.basetest import BaseTest

class TestLogin(BaseTest):
    def test_verify_login(self):
        self.login_foodmandu()
        time.sleep(2)
        homes = HomePage(self.driver)
        time.sleep(2)
        # verify login success
        assert homes.is_profile_visible(), "Login failed — Profile icon not found"
        logging.info("Login Successful & Verified")



import logging
import time

from page_objects.homepom.home_page import HomePage
from setup.basetest import BaseTest


class TestNegSearch(BaseTest):
    def test_search_item_not_available(self):
        self.login_foodmandu()
        homes = HomePage(self.driver)
        homes.search_bar('ghduhjsdgb123')
        time.sleep(3)
        homes.find_restaurant()
        time.sleep(3)
        msg = homes.get_search_message()

        assert "no results found" in msg.lower()
        logging.info("Invalid Item Searched")

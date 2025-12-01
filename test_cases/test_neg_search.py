from page_objects.homepom.home_page import HomePage
from page_objects.restaurantspom.restaurant_page import RestaurantPage
from setup.basetest import BaseTest


class TestNegSearch(BaseTest):
    def test_search_item_not_available(self):
        self.login_foodmandu()
        homes = HomePage(self.driver)
        homes.search_bar('ghduhjsdgb123')
        homes.find_restaurant()
        msg = homes.get_search_message()

        assert "no results found" in msg.lower()

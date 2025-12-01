from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from page_objects.homepom.home_page import HomePage
from page_objects.restaurantspom.restaurant_page import RestaurantPage
from setup.basetest import BaseTest

class TestRestaurantSelection(BaseTest):
    def test_select_different_restaurant(self):
        self.login_foodmandu()

        homes = HomePage(self.driver)
        homes.search_bar('Burger')
        homes.find_restaurant()

        restaurant_page = RestaurantPage(self.driver)
        restaurant_page.click_restaurant_by_index(2)

        # Verify page opened
        title = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, "//h1"))
        ).text

        assert title != "", "Restaurant page did not open!"

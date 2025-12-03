from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from page_objects.restaurantspom.restaurant_locators import RestaurantLocators

class RestaurantPageProperties(RestaurantLocators):
    def __init__(self):
        self.driver = None

    @property

    def restaurants(self):
        return self.driver.find_element(*RestaurantLocators.RESTAURANT_NAME)
    def restaurant_second(self):
        return self.driver.find_element(*RestaurantLocators.RESTAURANT_SECOND)
    def search_food(self):
        return self.driver.find_element(*RestaurantLocators.SEARCH_FOOD)
    def select_item(self):
        return self.driver.find_element(*RestaurantLocators.SELECT_ITEM)
    def select_next_item(self):
        return self.driver.find_element(*RestaurantLocators.SELECT_SECOND_ITEM)
    def select_item2(self):
        return self.driver.find_element(*RestaurantLocators.SELECT_ITEM2)
    def restaurant_list(self):
        return WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(self.RESTAURANT_LIST))
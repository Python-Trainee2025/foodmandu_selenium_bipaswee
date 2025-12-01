from selenium.webdriver import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from page_objects.restaurantspom.restaurant_props import RestaurantPageProperties


class RestaurantPage(RestaurantPageProperties):
    def __init__(self, driver):
        self.driver = driver

    def clear_search(self):
        box = self.driver.find_element(*self.SEARCH_FOOD)
        box.send_keys(Keys.CONTROL, 'a')
        box.send_keys(Keys.DELETE)


    def restaurants(self):
        self.driver.find_element(*RestaurantPageProperties.RESTAURANT_NAME).click()
    def search_food(self,search_again):
        self.driver.find_element(*RestaurantPageProperties.SEARCH_FOOD).send_keys(search_again)
    def select_item(self):
        self.driver.find_element(*RestaurantPageProperties.SELECT_ITEM).click()
    def select_next_item(self):
        self.driver.find_element(*RestaurantPageProperties.SELECT_SECOND_ITEM).click()

    def restaurant_list(self):
        return WebDriverWait(self.driver, 15).until(
            EC.presence_of_all_elements_located(RestaurantPageProperties.RESTAURANT_LIST)
        )

    def click_restaurant_by_index(self, index):
        restaurants = self.restaurant_list()
        restaurants[index].click()

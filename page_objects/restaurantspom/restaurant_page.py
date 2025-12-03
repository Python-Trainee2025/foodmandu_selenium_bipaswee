import time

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
    def restaurant_second(self):
        self.driver.find_element(*RestaurantPageProperties.RESTAURANT_SECOND).click()
    def search_food(self,search_again):
        self.driver.find_element(*RestaurantPageProperties.SEARCH_FOOD).send_keys(search_again)
    def select_item(self):
        self.driver.find_element(*RestaurantPageProperties.SELECT_ITEM).click()
    def select_next_item(self):
        self.driver.find_element(*RestaurantPageProperties.SELECT_SECOND_ITEM).click()

    def select_item2(self):
        wait = WebDriverWait(self.driver, 10)

        # Wait for element to appear
        element = wait.until(
            EC.presence_of_element_located(RestaurantPageProperties.SELECT_ITEM2)
        )

        # Scroll to element
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(1)

        # Wait until clickable
        try:
            wait.until(EC.element_to_be_clickable(RestaurantPageProperties.SELECT_ITEM2))
            element.click()
        except:
            # If still intercepted, use JS click
            self.driver.execute_script("arguments[0].click();", element)

    def restaurant_list(self):
        return WebDriverWait(self.driver, 15).until(
            EC.presence_of_all_elements_located(RestaurantPageProperties.RESTAURANT_LIST)
        )

    def click_restaurant_by_index(self, index):
        restaurants = self.restaurant_list()
        restaurants[index].click()

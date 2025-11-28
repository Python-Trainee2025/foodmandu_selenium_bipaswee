from page_objects.restaurantspom.restaurant_locators import RestaurantLocators

class RestaurantPageProperties(RestaurantLocators):
    def __init__(self):
        self.driver = None

    @property

    def restaurants(self):
        return self.driver.find_element(*RestaurantLocators.RESTAURANT_NAME)
    def search_food(self):
        return self.driver.find_element(*RestaurantLocators.SEARCH_FOOD)
    def select_item(self):
        return self.driver.find_element(*RestaurantLocators.SELECT_ITEM)
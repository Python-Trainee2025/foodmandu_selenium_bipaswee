from page_objects.restaurantspom.restaurant_props import RestaurantPageProperties


class RestaurantPage(RestaurantPageProperties):
    def __init__(self, driver):
        self.driver = driver

    def restaurants(self):
        self.driver.find_element(*RestaurantPageProperties.RESTAURANT_NAME).click()
    def search_food(self,search_again):
        self.driver.find_element(*RestaurantPageProperties.SEARCH_FOOD).send_keys(search_again)
    def select_item(self):
        self.driver.find_element(*RestaurantPageProperties.SELECT_ITEM).click()
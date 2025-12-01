from page_objects.cartpom.cart_locators import CartLocators

class CartPageProperties(CartLocators):
    def __init__(self):
        self.driver = None

    @property

    def notes(self):
        return self.driver.find_element(*CartLocators.ADD_NOTES)

    def add_to_bag(self):
        return self.driver.find_element(*CartLocators.ADD_TO_BAG)

    def view_items(self):
        return self.driver.find_element(*CartLocators.VIEW_ITEMS)
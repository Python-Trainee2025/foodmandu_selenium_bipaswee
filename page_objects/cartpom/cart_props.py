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
    def checkout_items(self):
        return self.driver.find_element(*CartLocators.CHECKOUT_BUTTON)
    def cart_items(self):
        return self.driver.find_element(*CartLocators.CART_BAG)
    def increase_quantity(self):
        return self.driver.find_element(*CartLocators.INCREASE_QUANTITY)
    def decrease_quantity(self):
        return self.driver.find_element(*CartLocators.DECREASE_QUANTITY)
    def remove_item(self):
        return self.driver.find_element(*CartLocators.REMOVE_ITEM)
    def cancel(self):
        return self.driver.find_element(*CartLocators.MODAL_CANCEL)
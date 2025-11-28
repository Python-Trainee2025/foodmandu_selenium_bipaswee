from page_objects.cartpom.cart_props import CartPageProperties


class CartPage(CartPageProperties):
    def __init__(self, driver):
        self.driver = driver

    def notes(self,notes):
        self.driver.find_element(*CartPageProperties.ADD_NOTES).send_keys(notes)
    def add_to_bag(self):
        self.driver.find_element(*CartPageProperties.ADD_TO_BAG).click()
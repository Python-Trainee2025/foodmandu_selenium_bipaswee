from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from page_objects.cartpom.cart_props import CartPageProperties


class CartPage(CartPageProperties):
    def __init__(self, driver):
        self.driver = driver

    def notes(self,notes):
        self.driver.find_element(*CartPageProperties.ADD_NOTES).send_keys(notes)
    def add_to_bag(self):
        self.driver.find_element(*CartPageProperties.ADD_TO_BAG).click()


    def view_items(self):
        element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(CartPageProperties.VIEW_ITEMS)
        )

        # scroll to the element to avoid being overlapped
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

        # small pause to allow UI animation to finish
        WebDriverWait(self.driver, 3).until(
            EC.element_to_be_clickable(CartPageProperties.VIEW_ITEMS)
        )

        element.click()
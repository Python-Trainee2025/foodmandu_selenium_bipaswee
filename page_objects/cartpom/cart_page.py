import time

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
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

        WebDriverWait(self.driver, 3).until(
            EC.element_to_be_clickable(CartPageProperties.VIEW_ITEMS)
        )

        element.click()

    def cart_items(self):
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(1)

        cart_icon = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((CartPageProperties.CART_BAG))
        )
        cart_icon.click()

    def checkout_items(self):
        checkout_btn = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(CartPageProperties.CHECKOUT_BUTTON)
        )
        checkout_btn.click()

    def increase_quantity(self):
        self.driver.find_element(*CartPageProperties.INCREASE_QUANTITY).click()
    def decrease_quantity(self):
        self.driver.find_element(*CartPageProperties.DECREASE_QUANTITY).click()
    def remove_item(self):
        self.driver.find_element(*CartPageProperties.REMOVE_ITEM).click()
    def cancel(self):
        cancel_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(CartPageProperties.MODAL_CANCEL)
        )
        cancel_btn.click()

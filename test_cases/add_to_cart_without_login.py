import logging
import time

from page_objects.cartpom.cart_page import CartPage
from page_objects.homepom.home_page import HomePage
from page_objects.loginpom.login_page import LoginPage
from page_objects.restaurantspom.restaurant_page import RestaurantPage
from setup.basetest import BaseTest


class TestFoodmanduWithoutLogin(BaseTest):
    def test_flow(self):
        self.open_login_page()
        homes = HomePage(self.driver)
        # search
        homes.search_bar('The Workshop Eatery')
        homes.find_restaurant()
        time.sleep(2)
        logging.info("Restaurant searched")

        # select restaurants
        select_restaurant = RestaurantPage(self.driver)
        select_restaurant.restaurant_second()
        time.sleep(2)
        logging.info("Restaurant selected")

        # search food
        search_food = RestaurantPage(self.driver)
        search_food.search_food('Chicken')
        time.sleep(2)
        logging.info("Food item searched")

        # add to cart
        search_food.select_item2()
        time.sleep(5)

        login = LoginPage(self.driver)
        login.login('loginproject03@gmail.com', 'foodmanduproject')
        login.login_button()
        logging.info("Login Successful")

        search_food.search_food('Chicken')
        search_food.select_item2()
        time.sleep(3)

        add_to_cart = CartPage(self.driver)
        add_to_cart.add_to_bag()
        time.sleep(2)
        logging.info("Item added to cart")

        add_to_cart.cart_items()
        add_to_cart.checkout_items()
        logging.info("Checkout Process")
        time.sleep(2)




import logging
import time

from page_objects.cartpom.cart_page import CartPage
from page_objects.homepom.home_page import HomePage
from page_objects.restaurantspom.restaurant_page import RestaurantPage
from setup.basetest import BaseTest


class TestCartActions(BaseTest):
    def test_increase(self):
        self.login_foodmandu()
        homes = HomePage(self.driver)
        # search
        homes.search_bar('The Workshop Eatery')
        time.sleep(2)
        homes.find_restaurant()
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
        add_to_cart = CartPage(self.driver)
        add_to_cart.increase_quantity()
        time.sleep(3)
        add_to_cart.decrease_quantity()
        time.sleep(3)
        logging.info("Item increased and decreased")

        print("Item added to cart")

    def test_remove_item(self):
        self.login_foodmandu()
        homes = HomePage(self.driver)
        # search
        homes.search_bar('The Workshop Eatery')
        time.sleep(2)
        homes.find_restaurant()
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
        add_to_cart = CartPage(self.driver)
        search_food = RestaurantPage(self.driver)
        search_food.select_item2()
        add_to_cart.add_to_bag()
        logging.info("Items added to cart")


        search_food = RestaurantPage(self.driver)
        search_food.select_item2()
        add_to_cart.remove_item()
        time.sleep(3)
        logging.info("Items removed from cart")
        time.sleep(2)

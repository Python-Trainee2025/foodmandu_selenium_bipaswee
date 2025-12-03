import logging
import time

from selenium.webdriver.common.by import By

from page_objects.cartpom.cart_page import CartPage
from page_objects.homepom.home_page import HomePage
from page_objects.loginpom.login_page import LoginPage
from page_objects.restaurantspom.restaurant_page import RestaurantPage
from setup.basetest import BaseTest


class TestFoodmandu(BaseTest):
    def test_end_to_end(self):
        self.open_login_page()
        #search restaurant
        homes = HomePage(self.driver)
        homes.search_bar('The Workshop Eatery')
        homes.find_restaurant()
        time.sleep(3)
        logging.info("Restaurant searched")

        # select restaurants
        select_restaurant = RestaurantPage(self.driver)
        select_restaurant.restaurant_second()
        time.sleep(3)
        logging.info("Restaurant selected")

        # search food item
        search_food = RestaurantPage(self.driver)
        search_food.search_food('Chicken')
        time.sleep(3)
        logging.info("Food item searched")

        # add to cart
        search_food.select_item2()
        time.sleep(3)

        #login
        login = LoginPage(self.driver)
        login.login('loginproject03@gmail.com', 'foodmanduproject')
        time.sleep(2)
        login.login_button()
        time.sleep(2)

        # verify login success
        assert homes.is_profile_visible(), "Login failed — Profile icon not found"
        logging.info("Login Successful & Verified")

        #select item
        search_food.search_food('Chicken')
        search_food.select_item2()
        logging.info("Food Item Selected")
        time.sleep(3)

        # increase and decrease quantity
        add_to_cart = CartPage(self.driver)
        add_to_cart.increase_quantity()
        logging.info("Item Quantity Increased")
        time.sleep(3)
        add_to_cart.decrease_quantity()
        logging.info("Item Quantity Decreased")
        time.sleep(3)

        #add to cart
        add_to_cart.add_to_bag()
        time.sleep(3)
        logging.info("Item Added To Cart")

        #remove item from the cart
        search_food = RestaurantPage(self.driver)
        search_food.select_item2()
        add_to_cart.remove_item()
        time.sleep(3)
        logging.info("Item Removed From Cart")
        time.sleep(2)

        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        #search item
        homes = HomePage(self.driver)
        homes.search_input('Burger')
        homes.find_restaurants_again()
        time.sleep(2)
        logging.info("Next Item searched")

        #select restaurants
        select_restaurant=RestaurantPage(self.driver)
        select_restaurant.restaurants()
        time.sleep(2)
        logging.info("Another Restaurant Selected")

        # search food
        search_food=RestaurantPage(self.driver)
        search_food.search_food('Bacon')
        time.sleep(2)
        logging.info("Food Searched")

        # add to cart
        search_food.select_item()
        time.sleep(3)

        add_to_cart = CartPage(self.driver)
        add_to_cart.notes('Extra Cheese')
        add_to_cart.add_to_bag()
        time.sleep(2)
        logging.info("Item Added To Cart With Notes")

        search_food.clear_search()
        time.sleep(2)
        search_food.search_food('Fries')
        search_food.select_next_item()
        add_to_cart.add_to_bag()
        logging.info("New Item Selected and Added To Cart")

        add_to_cart.cart_items()
        add_to_cart.checkout_items()
        logging.info("Checkout Process Entered")
        time.sleep(2)
        logging.info("Browser Closed, Session Ended")


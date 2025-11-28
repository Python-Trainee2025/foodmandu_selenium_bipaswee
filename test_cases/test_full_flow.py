import time

from page_objects.cartpom.cart_page import CartPage
from page_objects.homepom.home_page import HomePage
from page_objects.loginpom.login_page import LoginPage
from page_objects.restaurantspom.restaurant_page import RestaurantPage
from setup.basetest import BaseTest


class TestFoodmandu(BaseTest):

    def test_flow(self):
        self.driver.get("https://foodmandu.com/")
        time.sleep(3)
        print("Page Title: ", self.driver.title)

        # home page
        homes = HomePage(self.driver)
        homes.home_login()

        # login
        login = LoginPage(self.driver)
        login.login('loginproject03@gmail.com', 'foodmanduproject')
        login.login_button()
        print("Login Successful")

        #search
        homes.search_bar('Burger')
        homes.find_restaurant()
        time.sleep(2)
        print("Item searched")

        #select restaurants
        select_restaurant=RestaurantPage(self.driver)
        select_restaurant.restaurants()
        time.sleep(2)
        print("Restaurant selected")

        # search food
        search_food=RestaurantPage(self.driver)
        search_food.search_food('Bacon')
        time.sleep(2)
        print("Food searched")

        # add to cart
        search_food.select_item()
        time.sleep(5)

        add_to_cart=CartPage(self.driver)
        add_to_cart.notes('Extra Cheese')
        add_to_cart.add_to_bag()
        time.sleep(2)
        print("Item added to cart")






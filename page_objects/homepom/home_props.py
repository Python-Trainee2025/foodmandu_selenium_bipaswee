from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.core import driver

from page_objects.homepom.home_locators import HomeLocators

class HomePageProperties(HomeLocators):
    def __init__(self):
        self.driver = None

    @property

    def home_login(self):
        return self.driver.find_element(*HomeLocators.HOME_LOGIN)

    def search_bar(self):
        return self.driver.find_element(*HomeLocators.SEARCH_BAR)

    def find_restaurant(self):
        return self.driver.find_element(*HomeLocators.FIND_RESTAURANT)

    def search_input(self):
        return self.driver.find_element(*HomeLocators.SEARCH_INPUT)

    def find_restaurants(self):
        return self.driver.find_element(*HomeLocators.FIND_RESTAURANTS)
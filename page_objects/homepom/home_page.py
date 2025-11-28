from selenium.webdriver import Keys
from selenium.webdriver.support.wait import WebDriverWait

from page_objects.homepom.home_locators import HomeLocators
from page_objects.homepom.home_props import HomePageProperties


class HomePage(HomePageProperties):
    def __init__(self, driver):
        self.driver = driver

    def home_login(self):
        self.driver.find_element(*HomePageProperties.HOME_LOGIN).click()

    def search_bar(self,search):
        self.driver.find_element(*HomePageProperties.SEARCH_BAR).send_keys(search)

    def find_restaurant(self):
        self.driver.find_element(*HomePageProperties.FIND_RESTAURANT).click()


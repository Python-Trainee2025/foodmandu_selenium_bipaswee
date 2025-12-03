from selenium.webdriver import Keys
from selenium.webdriver.support.wait import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC
from page_objects.homepom.home_props import HomePageProperties


class HomePage(HomePageProperties):
    def __init__(self, driver):
        self.driver = driver

    def home_login(self):
        self.driver.find_element(*HomePageProperties.HOME_LOGIN).click()

    def search_bar(self,search):
        wait = WebDriverWait(self.driver, 10)

        # Always re-locate the element — prevents stale element error
        search_box = wait.until(EC.presence_of_element_located(HomePageProperties.SEARCH_BAR))

        # Extra protection: ensure clickable
        search_box = wait.until(EC.element_to_be_clickable(HomePageProperties.SEARCH_BAR))

        search_box.click()
        search_box.clear()
        search_box.send_keys(search)
        #self.driver.find_element(*HomePageProperties.SEARCH_BAR).send_keys(search)
        #search_box = WebDriverWait(self.driver, 20).until(
            #EC.presence_of_element_located(HomePageProperties.SEARCH_BAR)
        #)
        #search_box.clear()
        #search_box.send_keys(search)

    def find_restaurant(self):
        self.driver.find_element(*HomePageProperties.FIND_RESTAURANT).click()

    def is_restaurant_present(self):
        self.driver.find_element(*HomePageProperties.PROFILE_ICON).is_displayed()

    def is_profile_visible(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.PROFILE_ICON)
        ).is_displayed()

    def get_search_message(self):
        msg = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.NO_RESULTS_MSG)
        )
        return msg.text

    def search_input(self,search):
        #self.driver.find_element(*HomePageProperties.SEARCH_BAR).send_keys(search)
        search_inp = WebDriverWait(self.driver, 20).until(
            EC.presence_of_element_located(HomePageProperties.SEARCH_INPUT)
        )
        search_inp.clear()
        search_inp.send_keys(search)

    def find_restaurants_again(self):
        find_button = WebDriverWait(self.driver, 20).until(
            EC.presence_of_element_located(HomePageProperties.FIND_RESTAURANTS)
        )
        find_button.click()
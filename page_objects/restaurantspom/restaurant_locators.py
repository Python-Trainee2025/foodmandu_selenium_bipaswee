from selenium.webdriver.common.by import By

class RestaurantLocators:
    RESTAURANT_LIST = (By.XPATH, "//div[@ng-repeat='vendor in vendors']//a[contains(@href,'/Restaurant/Details')]")
    RESTAURANT_NAME = (By.XPATH, "//section[2]//a[normalize-space(text())='Burger Shack - Kamaladi']")
    SEARCH_FOOD = (By.XPATH, "//section[3]//input")
    SELECT_ITEM=(By.XPATH,"//ul[@class='nav flex-column menu__items']//li[.//span[normalize-space()='Baconiser']]")
    SELECT_SECOND_ITEM=(By.XPATH,"//ul[@class='nav flex-column menu__items']//li[.//span[normalize-space()='French Fries']]")
    RESTAURANT_SECOND = (By.XPATH, "//div[@ng-repeat='vendor in vendors']//a[contains(@href,'/Restaurant/Details/326')]")

    SELECT_ITEM2=(By.XPATH,"//li[contains(@ng-click,'ShowAddUpdateItemDialog')][.//span[text()='Nashville Style Chicken Burger']]")
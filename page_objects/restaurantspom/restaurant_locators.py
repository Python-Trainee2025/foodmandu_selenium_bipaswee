from selenium.webdriver.common.by import By

class RestaurantLocators:
   RESTAURANT_NAME = (By.XPATH, "/html/body/div[2]/section[2]/div/div[2]/div[2]/div[1]/div[1]/div[3]/a")
   SEARCH_FOOD=(By.XPATH,"/html/body/div[3]/section[3]/div[2]/div[1]/div/div[2]/div[1]/div[2]/div/div/input")
   SELECT_ITEM=(By.XPATH,"//ul[@class='nav flex-column menu__items']//li[.//span[normalize-space()='Baconiser']]")
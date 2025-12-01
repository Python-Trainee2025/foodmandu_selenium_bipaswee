from selenium.webdriver.common.by import By

class CartLocators:

    ADD_NOTES=(By.XPATH, "//div[@id='modal-body']//textarea")
    ADD_TO_BAG=(By.XPATH,"//div//button[contains(@class,'btn--add-to-cart')]//span[text()='Add to Bag']")
    VIEW_ITEMS = (By.XPATH,"/html/body/header/div[2]/div/div[3]/ul/li[4]")
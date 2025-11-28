from selenium.webdriver.common.by import By


class HomeLocators:
    HOME_LOGIN=(By.CSS_SELECTOR, ".btn.btn--hollow.hidden-sm-down")

    SEARCH_BAR=(By.XPATH,"/html/body/div[2]/section[1]/div[1]/div/div/div/div[1]/input")
    FIND_RESTAURANT=(By.XPATH,"//button[contains(@class,'btn--primary') and contains(@class,'btn-lg')]")
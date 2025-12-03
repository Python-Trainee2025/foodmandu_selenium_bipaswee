from selenium.webdriver.common.by import By


class HomeLocators:
    HOME_LOGIN = (By.XPATH, "//*[contains(text(),'Login') and (@ng-click='OpenLoginForm()' or contains(@href,'Login'))]")
    PROFILE_ICON = (By.XPATH, "//li[@title='My Profile']")
    SEARCH_BAR = (By.XPATH, "//input[@type='search' and contains(@class,'search')]")
    FIND_RESTAURANT = (By.XPATH, "//button[contains(@class,'btn--primary') and contains(@class,'btn-lg')]")
    NO_RESULTS_MSG = (By.XPATH,"//h3[contains(text(),'No results found')]")
    SEARCH_INPUT = (By.XPATH,"//input[@placeholder='Restaurant name or cuisine']")
    FIND_RESTAURANTS = (By.XPATH,"//a[@ng-click='SearchBy()']")

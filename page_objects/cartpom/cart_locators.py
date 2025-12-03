from selenium.webdriver.common.by import By

class CartLocators:

    ADD_NOTES=(By.XPATH, "//div[@id='modal-body']//textarea")
    ADD_TO_BAG=(By.XPATH,"//div//button[contains(@class,'btn--add-to-cart')]//span[text()='Add to Bag']")
    VIEW_ITEMS = (By.XPATH,"/html/body/header/div[2]/div/div[3]/ul/li[4]")

    CART_BAG=((By.CSS_SELECTOR, "li[title='My Bag']"))
    CHECKOUT_BUTTON=(By.XPATH,"//button[contains(@ng-click,'CheckOutIfApplicable') and contains(.,'Proceed to Checkout')]")

    INCREASE_QUANTITY = (By.XPATH, "//span[contains(@ng-click,'UpdateQuantityFromCart') and contains(@ng-click,'+1') and contains(@class,'icon-add')]")
    DECREASE_QUANTITY = (By.XPATH,"//span[contains(@ng-click,'UpdateQuantityFromCart') and contains(@ng-click,'-1') and contains(@class,'icon-remove')]")
    REMOVE_ITEM = (By.XPATH,"//button[contains(@ng-click,'RemoveCartItem') and contains(@class,'btn-secondary--remove-item')]")
    MODAL_CANCEL = (By.XPATH,"//div[@class='modal-action modal-action--cancel' and not(contains(@style,'display:none'))]")

import logging
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from page_objects.homepom.home_page import HomePage
from page_objects.loginpom.login_page import LoginPage

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s: %(message)s')
logger = logging.getLogger(__name__)
# logger.info("Logger initialized for test_logs")
class BaseTest:
    def setup_method(self):
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--disable-popup-blocking")
        chrome_options.add_argument("--disable-infobars")
        chrome_options.add_argument("guest")
        prefs={

            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection_enabled": False


        }
        chrome_options.add_experimental_option("prefs",prefs)

        driver = webdriver.Chrome(options=chrome_options)
        self.driver = driver
        self.driver.maximize_window()

    def teardown_method(self):
        self.driver.quit()

    def open_url(self, url):
        self.driver.get(url)

    def open_login_page(self):
        self.driver.get("https://foodmandu.com/")
        print("Page Title: ", self.driver.title)

    def login_foodmandu(self):
        self.driver.get("https://foodmandu.com/")
        print("Page Title: ", self.driver.title)
        homes = HomePage(self.driver)
        homes.home_login()

        login = LoginPage(self.driver)
        login.login('loginproject03@gmail.com', 'foodmanduproject')
        login.login_button()
        logging.info("Login Successful")



from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    # Locators
    username = (By.ID, "user-name")
    password = (By.ID, "password")
    login_button = (By.ID, "login-button")
    products_title = (By.CLASS_NAME, "title")
    error_message = (By.CLASS_NAME, "error-message-container")

    # Page actions
    def enter_username(self, username):
        self.driver.find_element(*self.username).send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(*self.password).send_keys(password)

    # def click_login(self):
    #     self.driver.find_element(*self.login_button).click()

    # def is_products_page_displayed(self):
    #     return self.driver.find_element(*self.products_title).is_displayed()
    
    # def get_error_message(self):
    #     return self.driver.find_element(*self.error_message).text

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
    def wait_for_element(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        )
    def is_products_page_displayed(self):
        return self.wait_for_element(self.products_title).is_displayed()

    def get_error_message(self):
        return self.wait_for_element(self.error_message).text

    def click_login(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.login_button)
        ).click()
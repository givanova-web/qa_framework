from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from .base_page import BasePage
from config.config import BASE_URL


class LoginPage(BasePage):
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "submit")
    SUCCESS_MSG = (By.XPATH, "//h1[contains(text(), 'Logged In Successfully')]")
    ERROR_MSG = (By.ID, "error")
    def open_login_page(self):
        self.open(BASE_URL)

    def login(self, username: str, password: str):
        self.driver.find_element(*self.USERNAME).send_keys(username)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.LOGIN_BTN).click()

    def is_login_successful(self) -> bool:
        try:
            elem = self.driver.find_element(*self.SUCCESS_MSG)
            return elem.is_displayed()
        except NoSuchElementException:
            return False

    def is_error_displayed(self):
        return self.is_visible(self.ERROR_MSG)
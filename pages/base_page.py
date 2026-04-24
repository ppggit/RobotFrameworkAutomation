from selenium.webdriver.common.by import By
from SeleniumLibrary import SeleniumLibrary

class BasePage:
    def __init__(self, selenium_lib: SeleniumLibrary):
        self.selenium_lib = selenium_lib

    def open_page(self, url):
        self.selenium_lib.go_to(url)

    def click_element(self, locator):
        self.selenium_lib.click_element(locator)

    def input_text(self, locator, text):
        self.selenium_lib.input_text(locator, text)

    def get_text(self, locator):
        return self.selenium_lib.get_text(locator)

    def wait_until_element_is_visible(self, locator, timeout=10):
        self.selenium_lib.wait_until_element_is_visible(locator, timeout)
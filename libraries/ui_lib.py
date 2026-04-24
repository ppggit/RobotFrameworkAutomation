import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from robot.api.deco import keyword
from SeleniumLibrary import SeleniumLibrary
from pages.login_page import LoginPage

class UILib:
    def __init__(self):
        self.selenium = SeleniumLibrary()
        self.login_page = LoginPage(self.selenium)

    @keyword
    def open_login_page(self):
        self.selenium.open_browser('https://the-internet.herokuapp.com/login', 'Chrome')
        self.selenium.maximize_browser_window()

    @keyword
    def login(self, username, password):
        self.login_page.login(username, password)

    @keyword
    def get_flash_message(self):
        return self.login_page.get_flash_message()

    @keyword
    def close_browser(self):
        self.selenium.close_all_browsers()
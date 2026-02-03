from selenium.webdriver.common.by import By
from core.base_page import BasePage


class WelcomePage(BasePage):

    ACCEPT_BUTTON = (By.ID, "com.yourapp:id/accept")

    def accept_terms(self):
        self.click("Accept & Continue")

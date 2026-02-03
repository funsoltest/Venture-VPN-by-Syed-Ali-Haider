from selenium.webdriver.common.by import By
from core.base_page import BasePage


class LanguagePage(BasePage):

    ENGLISH_OPTION = (By.XPATH, "//android.widget.TextView[@text='English']")

    def select_english(self):
        self.click(self.ENGLISH_OPTION)

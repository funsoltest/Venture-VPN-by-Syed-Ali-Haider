from core.base_page import BasePage

class LanguagePage(BasePage):

    def select_english(self):
        self.click_text("English")
        self.click_text("Next")

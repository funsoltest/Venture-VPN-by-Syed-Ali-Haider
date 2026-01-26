from core.base_page import BasePage

class WelcomePage(BasePage):

    def accept_terms(self):
        self.click_text("Accept")

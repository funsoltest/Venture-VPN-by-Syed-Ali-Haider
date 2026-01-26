from core.base_page import BasePage

class OnboardingPage(BasePage):

    def complete_onboarding(self):
        self.click_text("Next")
        self.click_text("Finish")

from selenium.webdriver.common.by import By
from core.base_page import BasePage


class OnboardingPage(BasePage):

    NEXT_BUTTON = (By.ID, "com.yourapp:id/next")

    def complete_onboarding(self):
        for _ in range(3):
            self.click(self.NEXT_BUTTON)

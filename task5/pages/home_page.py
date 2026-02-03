import time
from core.base_page import BasePage


class HomePage(BasePage):

    def stay_on_home_and_close(self):
        time.sleep(30)
        self.driver.quit()

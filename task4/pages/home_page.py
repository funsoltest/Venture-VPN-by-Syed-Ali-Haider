from core.base_page import BasePage
import time

class HomePage(BasePage):

    def wait_for_connection(self):
        time.sleep(30)

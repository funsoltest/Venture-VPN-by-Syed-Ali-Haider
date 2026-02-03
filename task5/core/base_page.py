from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class BasePage:
    DEFAULT_TIMEOUT = 20

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.DEFAULT_TIMEOUT)

    # ---------- WAIT METHODS ----------

    def wait_for_presence(self, locator):
        return self.wait.until(
            EC.presence_of_element_located(locator)
        )

    def wait_for_visibility(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_clickable(self, locator):
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    # ---------- INTERACTION METHODS ----------

    def click(self, locator):
        element = self.wait_for_clickable(locator)
        element.click()

    def type(self, locator, text):
        element = self.wait_for_visibility(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        element = self.wait_for_visibility(locator)
        return element.text

    def is_displayed(self, locator):
        try:
            return self.wait_for_visibility(locator).is_displayed()
        except:
            return False

    # ---------- TEXT BASED (OPTIONAL BUT USEFUL) ----------

    def click_text(self, text):
        locator = (By.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{text}")')
        self.click(locator)

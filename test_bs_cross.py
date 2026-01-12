from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# -----------------------------
# Appium Capabilities
# -----------------------------
options = UiAutomator2Options()
options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.app = r"C:\Users\haider\Downloads\AppiumTest\Venture Vpn.apk"

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
wait = WebDriverWait(driver, 20)

print("App launched successfully")

# -----------------------------
# 1️⃣ Accept & Continue Screen
# -----------------------------
try:
    accept_btn = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textContains("Accept")')
        )
    )
    accept_btn.click()
    print("Clicked Accept & Continue")
except:
    print("Accept button not found")

# -----------------------------
# 2️⃣ Loading Progress Screen
# -----------------------------
print("Waiting for loading screen to complete...")
time.sleep(8)

# -----------------------------
# 3️⃣ Language Selection Screen
# -----------------------------
try:
    english_lang = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textContains("English")')
        )
    )
    english_lang.click()
    print("English selected")

    next_btn = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textContains("Next")')
        )
    )
    next_btn.click()
    print("Clicked Next on language screen")

except:
    print("Language screen elements not found")

# -----------------------------
# 4️⃣ Next Screen → Next Button
# -----------------------------
try:
    next_btn_2 = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textContains("Next")')
        )
    )
    next_btn_2.click()
    print("Clicked Next on second screen")
except:
    print("Second Next button not found")

# -----------------------------
# 5️⃣ Final Screen → Finish
# -----------------------------
try:
    finish_btn = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textContains("Finish")')
        )
    )
    finish_btn.click()
    print("Clicked Finish")
except:
    print("Finish button not found")

# =============================
# 6️⃣ HOME → BACK PRESS
# =============================
time.sleep(3)
print("Pressing device BACK button")
driver.press_keycode(4)   # Android BACK

# =============================
# 7️⃣ Bottom Sheet → Cross Click
# =============================
try:
    close_btn = wait.until(
        EC.element_to_be_clickable(
            # 🔴 Replace locator if needed
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().descriptionContains("Close")')
        )
    )
    close_btn.click()
    print("Bottom sheet closed by clicking cross")
except:
    print("Cross button not found on bottom sheet")

# -----------------------------
# End Test
# -----------------------------
print("Test completed successfully")
driver.quit()

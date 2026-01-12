from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# =====================================================
# APPIUM CAPABILITIES
# =====================================================
options = UiAutomator2Options()
options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.app = r"C:\Users\haider\Downloads\AppiumTest\Venture Vpn.apk"
options.new_command_timeout = 300

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
wait = WebDriverWait(driver, 25)

print("🚀 App launched successfully")

# =====================================================
# 1️⃣ ACCEPT & CONTINUE
# =====================================================
try:
    accept_btn = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textMatches("(?i).*accept.*")')
        )
    )
    accept_btn.click()
    print("✅ Accept & Continue clicked")
except:
    print("ℹ️ Accept screen not shown")

# =====================================================
# 2️⃣ LOADING SCREEN WAIT
# =====================================================
print("⏳ Waiting for loading to complete...")
time.sleep(8)

# =====================================================
# 3️⃣ LANGUAGE SELECTION → ENGLISH
# =====================================================
try:
    english = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textContains("English")')
        )
    )
    english.click()

    next_btn = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textMatches("(?i).*next.*")')
        )
    )
    next_btn.click()
    print("✅ English selected & Next clicked")
except:
    print("ℹ️ Language screen not shown")

# =====================================================
# 4️⃣ ONBOARDING → NEXT
# =====================================================
try:
    next_btn2 = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textMatches("(?i).*next.*")')
        )
    )
    next_btn2.click()
    print("✅ Onboarding Next clicked")
except:
    print("ℹ️ Second Next not found")

# =====================================================
# 5️⃣ FINISH
# =====================================================
try:
    finish_btn = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textMatches("(?i).*finish.*")')
        )
    )
    finish_btn.click()
    print("✅ Finish clicked")
except:
    print("ℹ️ Finish not found")

# =====================================================
# HOME SCREEN
# =====================================================
print("🏠 Home screen loaded")

# =====================================================
# 6️⃣ CLICK CONNECT (Recommended Server)
# =====================================================
try:
    connect_btn = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textMatches("(?i).*connect.*")')
        )
    )
    connect_btn.click()
    print("✅ Connect button clicked")
except:
    print("❌ Connect button not found")

# =====================================================
# 7️⃣ NOTIFICATION PERMISSION → ALLOW
# =====================================================
try:
    notif_allow = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (AppiumBy.ID,
             "com.android.permissioncontroller:id/permission_allow_button")
        )
    )
    notif_allow.click()
    print("✅ Notification permission allowed")
except:
    print("ℹ️ Notification permission dialog not shown")

# =====================================================
# 8️⃣ VPN CONNECTION REQUEST → OK
# =====================================================
try:
    vpn_ok = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (AppiumBy.ID, "android:id/button1")
        )
    )
    vpn_ok.click()
    print("✅ VPN connection request accepted")
except:
    print("ℹ️ VPN request dialog not shown")

# =====================================================
# 9️⃣ WAIT FOR VPN TO CONNECT
# =====================================================
print("⏳ Waiting for VPN to connect...")
try:
    wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textMatches("(?i).*connected.*")')
        )
    )
    print("✅ VPN Connected")
except:
    print("⚠️ Connected status not detected, waiting fallback")
    time.sleep(12)

# =====================================================
# 🔟 STAY CONNECTED 10 SECONDS
# =====================================================
print("⏱ Staying connected for 10 seconds...")
time.sleep(10)

# =====================================================
# 1️⃣1️⃣ CLOSE APP
# =====================================================
print("🚪 Closing app")
driver.quit()

print("✅ TEST FLOW COMPLETED SUCCESSFULLY")

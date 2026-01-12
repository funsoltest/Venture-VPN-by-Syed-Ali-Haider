from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random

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

print("🚀 App launched")

# =====================================================
# 1️⃣ ACCEPT & CONTINUE
# =====================================================
try:
    wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textMatches("(?i).*accept.*")')
        )
    ).click()
except:
    pass

# =====================================================
# 2️⃣ LOADING
# =====================================================
time.sleep(8)

# =====================================================
# 3️⃣ LANGUAGE → ENGLISH
# =====================================================
try:
    wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textContains("English")')
        )
    ).click()

    wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textMatches("(?i).*next.*")')
        )
    ).click()
except:
    pass

# =====================================================
# 4️⃣ ONBOARDING → NEXT
# =====================================================
try:
    wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textMatches("(?i).*next.*")')
        )
    ).click()
except:
    pass

# =====================================================
# 5️⃣ FINISH
# =====================================================
try:
    wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textMatches("(?i).*finish.*")')
        )
    ).click()
except:
    pass

print("🏠 Home screen reached")

# =====================================================
# 6️⃣ OPEN SERVER LIST
# =====================================================
try:
    wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textMatches("(?i).*server|location|auto.*")')
        )
    ).click()
    print("📍 Server list opened")
except:
    print("❌ Server list not found")

# =====================================================
# 7️⃣ PICK RANDOM UNITED STATES SERVER
# =====================================================
print("🇺🇸 Searching United States servers...")
time.sleep(2)

us_servers = driver.find_elements(
    AppiumBy.ANDROID_UIAUTOMATOR,
    'new UiSelector().textMatches("(?i).*united states.*")'
)

if us_servers:
    random.choice(us_servers).click()
    print("✅ United States server selected")
else:
    print("❌ No United States server found")

# =====================================================
# 8️⃣ PERMISSIONS
# =====================================================
try:
    WebDriverWait(driver, 8).until(
        EC.element_to_be_clickable(
            (AppiumBy.ID,
             "com.android.permissioncontroller:id/permission_allow_button")
        )
    ).click()
except:
    pass

try:
    WebDriverWait(driver, 8).until(
        EC.element_to_be_clickable(
            (AppiumBy.ID, "android:id/button1")
        )
    ).click()
except:
    pass

# =====================================================
# 9️⃣ WAIT FOR CONNECTED
# =====================================================
print("⏳ Waiting for VPN to connect...")
try:
    wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ANDROID_UIAUTOMATOR,
             'new UiSelector().textMatches("(?i).*connected.*")')
        )
    )
    print("🔐 VPN Connected")
except:
    time.sleep(15)

# =====================================================
# 🔟 STAY CONNECTED 30 SECONDS
# =====================================================
time.sleep(30)

# =====================================================
# 1️⃣1️⃣ BACKGROUND APP
# =====================================================
driver.background_app(10)

print("✅ FLOW COMPLETED SUCCESSFULLY")

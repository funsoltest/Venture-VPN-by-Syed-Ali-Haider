from appium import webdriver
from appium.options.android import UiAutomator2Options

class BaseDriver:

    driver = None

    @classmethod
    def start_app(cls):
        if cls.driver is None:
            options = UiAutomator2Options()
            options.platform_name = "Android"
            options.automation_name = "UiAutomator2"
            options.app = r"C:\Users\haider\Downloads\AppiumTest\Venture Vpn.apk"
            #options.app_package = "fast.free.vpn.proxy"
            #options.app_activity = "com.example.vpn.MainActivity"
            #options.device_name = "24021JEGR00133"
            #options.platform_version = "16"
            options.new_command_timeout = 300

            cls.driver = webdriver.Remote(
                "http://127.0.0.1:4723",
                options=options
            )
        return cls.driver

    @classmethod
    def quit_app(cls):
        if cls.driver:
            cls.driver.quit()
            cls.driver = None

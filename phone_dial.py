from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.android import UiAutomator2Options
import time

# Desired Capabilities
desired_caps = {
    "platformName": "Android",
    "platformVersion": "15",  # Match your emulator version
    "deviceName": "emulator-5554",
    "automationName": "UiAutomator2",
    "noReset": True
}

options = UiAutomator2Options().load_capabilities(desired_caps)
appium_server_url = "http://127.0.0.1:4723/wd/hub"

driver = webdriver.Remote(command_executor=appium_server_url, options=options)
driver.implicitly_wait(10)

# ✅ Click Phone icon
phone_icon = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Phone")
phone_icon.click()
print("Phone app opened.")

time.sleep(3)
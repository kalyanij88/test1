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

# ✅ Launch Dialer using mobile: startActivity
driver.execute_script("mobile: startActivity", {
    "intent": "com.android.dialer/.DialtactsActivity"
})

# ✅ Dial number
number_to_dial = "1234567890"
for digit in number_to_dial:
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, digit).click()

print(f"Dialed number: {number_to_dial}")

# ✅ Click Call button
call_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "dial")
call_button.click()
print("Call initiated.")

time.sleep(5)

# ✅ End call
end_call_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "End call")
end_call_button.click()
print("Call ended.")

driver.quit()
"""
Task-05: Exercise 5 — Radio Button Selection
1. Locate the available radio options.
2. Select one option and verify its selected state.
3. Select another option and observe that only one option
   in the same group remains selected.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

# Locate the radio options in the group
radio_one = driver.find_element(By.XPATH, '//input[@type="radio"][@value="one"]')
radio_two = driver.find_element(By.XPATH, '//input[@type="radio"][@value="two"]')

# Select the first option and verify its state
radio_one.click()
time.sleep(1)
print("Radio 'one' selected:", radio_one.is_selected())
print("Radio 'two' selected:", radio_two.is_selected())
print("-" * 40)

# Select the second option
radio_two.click()
time.sleep(1)
print("After selecting 'two':")
print("Radio 'one' selected:", radio_one.is_selected())
print("Radio 'two' selected:", radio_two.is_selected())

# Only one radio in the same group should remain selected
selected_count = sum(1 for r in (radio_one, radio_two) if r.is_selected())
print("Number of radios selected in the group:", selected_count)

driver.quit()

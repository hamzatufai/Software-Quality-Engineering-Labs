"""
Task-02: Example 2 — Checkboxes and Radio Buttons
Locate a checkbox by ID and a radio option, check the checkbox state
before clicking, then verify its state after the action using is_selected().

Page used: the official Selenium web-form test page, which contains
standard checkboxes and radio buttons.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

# Checkbox — check state before clicking
checkbox = driver.find_element(By.ID, "my-check-1")
print("Checkbox selected before click:", checkbox.is_selected())

# Click the checkbox and verify after
checkbox.click()
time.sleep(1)
print("Checkbox selected after click:", checkbox.is_selected())

# Radio option — select a radio and verify its state
radio = driver.find_element(By.XPATH, '//input[@type="radio"][@value="two"]')
radio.click()
time.sleep(1)
print("Radio 'two' selected:", radio.is_selected())

driver.quit()

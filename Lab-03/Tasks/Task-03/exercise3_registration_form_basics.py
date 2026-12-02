"""
Task-03: Exercise 3 — Registration Form Basics
1. Open the DemoQA practice form.
2. Fill first name, last name, and email.
3. Select a gender option and enter a mobile number.
4. Verify the entered values before closing the browser.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

# Fill first name, last name, and email
first_name = driver.find_element(By.ID, "firstName")
first_name.send_keys("Ali")

last_name = driver.find_element(By.ID, "lastName")
last_name.send_keys("Khan")

email = driver.find_element(By.ID, "userEmail")
email.send_keys("ali.khan@example.com")

# Select a gender option (radio button)
gender = driver.find_element(
    By.XPATH, '//label[text()="Male"]'
)
gender.click()

# Enter a mobile number
mobile = driver.find_element(By.ID, "userNumber")
mobile.send_keys("03001234567")

time.sleep(1)

# Verify the entered values
print("First name:", first_name.get_attribute("value"))
print("Last name:", last_name.get_attribute("value"))
print("Email:", email.get_attribute("value"))
print("Mobile:", mobile.get_attribute("value"))
print("Gender selected:", driver.find_element(By.XPATH, '//input[@id="gender-radio-1"]').is_selected())

driver.quit()

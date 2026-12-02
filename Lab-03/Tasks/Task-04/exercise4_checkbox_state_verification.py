"""
Task-04: Exercise 4 — Checkbox State Verification
1. Locate a checkbox and record its initial state with is_selected().
2. Click it and verify the new state.
3. Click it again and verify that it returns to its original state.
Do not assume its initial state.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/checkboxes")

checkbox = driver.find_element(By.XPATH, '(//input[@type="checkbox"])[1]')

# Record the initial state
initial_state = checkbox.is_selected()
print("Initial state:", initial_state)

# Click once and verify the new state
checkbox.click()
time.sleep(1)
after_first_click = checkbox.is_selected()
print("After first click:", after_first_click)

# Click again and verify it returns to the original state
checkbox.click()
time.sleep(1)
after_second_click = checkbox.is_selected()
print("After second click:", after_second_click)

if initial_state == after_second_click:
    print("Checkbox returned to its original state.")
else:
    print("Checkbox did NOT return to its original state.")

driver.quit()

"""
Task-06: Exercise 6 — Dropdown Selection
1. Locate a standard HTML select dropdown.
2. Select options by visible text, index, and value.
3. Print the selected option after each action.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

dropdown = driver.find_element(By.NAME, "my-select")
select = Select(dropdown)

# Select by visible text
select.select_by_visible_text("Two")
time.sleep(1)
print("By visible text ->", select.first_selected_option.text)

# Select by index
select.select_by_index(3)
time.sleep(1)
print("By index        ->", select.first_selected_option.text)

# Select by value
select.select_by_value("1")
time.sleep(1)
print("By value        ->", select.first_selected_option.text)

driver.quit()

"""
Task-04: Exercise 4 — Locate a Username Field
1. Open a login page.
2. Locate the username field using at least three different locator strategies.
3. Print a short message after each successful lookup.
4. Close the browser.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")

# Locator strategy 1: By.ID
username_by_id = driver.find_element(By.ID, "username")
print("Located username field by ID.")

# Locator strategy 2: By.NAME (this page's field also has a name attribute)
username_by_name = driver.find_element(By.NAME, "username")
print("Located username field by NAME.")

# Locator strategy 3: By.CSS_SELECTOR
username_by_css = driver.find_element(By.CSS_SELECTOR, "#username")
print("Located username field by CSS Selector.")

# Locator strategy 4 (extra): By.XPATH
username_by_xpath = driver.find_element(By.XPATH, '//input[@id="username"]')
print("Located username field by XPath.")

driver.quit()

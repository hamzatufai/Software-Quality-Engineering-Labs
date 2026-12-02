"""
Task-01: Example 1 — Locating by ID, Name, Class, Tag, and CSS
Open the W3Schools HTML forms page, locate an element by ID,
count links by tag name, and find a submit input using a CSS selector.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_forms.asp")

# By ID
elem_id = driver.find_element(By.ID, "fname")
print("Found by ID:", elem_id.get_attribute("placeholder"))

# By Tag Name — find all links
links = driver.find_elements(By.TAG_NAME, "a")
print("Total links on page:", len(links))

# By CSS Selector
btn = driver.find_element(By.CSS_SELECTOR, 'input[type="submit"]')
print("Button found:", btn.get_attribute("value"))

driver.quit()

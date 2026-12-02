"""
Task-03: Exercise 3 — Count Links on Wikipedia
1. Open the Wikipedia homepage using Selenium.
2. Use By.TAG_NAME to locate all anchor (<a>) elements.
3. Print the total number of links found.
4. Close the browser using quit().
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.wikipedia.org")

# Locate all anchor elements by tag name
links = driver.find_elements(By.TAG_NAME, "a")

# Print the total number of links found
print("Total links on Wikipedia homepage:", len(links))

# Close the browser
driver.quit()

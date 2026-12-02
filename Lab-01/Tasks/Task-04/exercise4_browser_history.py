"""
Task-04: Exercise 4 — Browser History
1. Launch Chrome.
2. Open three different web pages in sequence.
3. Use back() twice.
4. Print the current page title after the Back operations.
5. Use forward() once.
6. Print the current page title again.
7. Close the browser.
"""
from selenium import webdriver
import time

pages = [
    "https://www.google.com",
    "https://www.wikipedia.org",
    "https://www.python.org",
]

driver = webdriver.Chrome()

# Open three pages in sequence
for page in pages:
    driver.get(page)
    time.sleep(2)
    print("Opened:", driver.title)

# Use back() twice
driver.back()
driver.back()
time.sleep(2)
print("After back() twice, Title:", driver.title)

# Use forward() once
driver.forward()
time.sleep(2)
print("After forward() once, Title:", driver.title)

# Close the browser
driver.quit()

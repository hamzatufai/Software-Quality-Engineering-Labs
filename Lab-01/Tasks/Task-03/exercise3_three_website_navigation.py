"""
Task-03: Exercise 3 — Three Website Navigation
1. Launch Chrome using Selenium.
2. Open three different websites.
3. Print the title and current URL of each website.
4. Use back() twice and print the current page title.
5. Use forward() once and print the current page title.
6. Close the browser using quit().
"""
from selenium import webdriver
import time

sites = [
    "https://www.google.com",
    "https://www.wikipedia.org",
    "https://www.python.org",
]

driver = webdriver.Chrome()

# Open three websites and print title + current URL of each
for site in sites:
    driver.get(site)
    time.sleep(2)
    print("Website:", site)
    print("Title:", driver.title)
    print("Current URL:", driver.current_url)
    print("-" * 50)

# Use back() twice and print the current page title
driver.back()
driver.back()
time.sleep(2)
print("After back() twice, Title:", driver.title)

# Use forward() once and print the current page title
driver.forward()
time.sleep(2)
print("After forward() once, Title:", driver.title)

# Close the browser
driver.quit()

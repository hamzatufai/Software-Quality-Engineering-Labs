"""
Task-06: Exercise 6 — Complete Navigation Test
1. Launch Chrome and maximize the browser window.
2. Open the first website and print its title and current URL.
3. Navigate to a second website and print its title and current URL.
4. Use back() and print the current title.
5. Use forward() and print the current title.
6. Refresh the page and print the title again.
7. Close the browser using quit().
"""
from selenium import webdriver
import time

driver = webdriver.Chrome()

# Maximize the browser window
driver.maximize_window()

# Open the first website
driver.get("https://www.google.com")
time.sleep(2)
print("First Website  -> Title:", driver.title, "| URL:", driver.current_url)

# Navigate to the second website
driver.get("https://www.wikipedia.org")
time.sleep(2)
print("Second Website -> Title:", driver.title, "| URL:", driver.current_url)

# Use back() and print the current title
driver.back()
time.sleep(2)
print("After back(),     Title:", driver.title)

# Use forward() and print the current title
driver.forward()
time.sleep(2)
print("After forward(),  Title:", driver.title)

# Refresh the page and print the title again
driver.refresh()
time.sleep(2)
print("After refresh(),  Title:", driver.title)

# Close the browser
driver.quit()

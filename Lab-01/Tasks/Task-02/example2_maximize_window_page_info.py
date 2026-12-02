"""
Task-02: Example 2 — Maximize Window & Read Page Info
Launch Chrome maximized, open python.org, print current URL and title.
"""
from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.python.org")

print("Current URL:", driver.current_url)
print("Page Title:", driver.title)

driver.quit()

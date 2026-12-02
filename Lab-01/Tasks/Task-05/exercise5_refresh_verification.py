"""
Task-05: Exercise 5 — Refresh Verification
1. Launch Chrome and open a website.
2. Store the page title before refresh.
3. Refresh the page.
4. Store the page title after refresh.
5. Compare the two titles and print whether they remained the same.
6. Close the browser.
"""
from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://www.python.org")
time.sleep(2)

# Title before refresh
title_before = driver.title
print("Title before refresh:", title_before)

# Refresh the page
driver.refresh()
time.sleep(2)

# Title after refresh
title_after = driver.title
print("Title after refresh:", title_after)

# Compare the two titles
if title_before == title_after:
    print("The title remained the same before and after refresh.")
else:
    print("The title changed after refresh.")

# Close the browser
driver.quit()

"""
Task-01: Exercise 1 — Implicit Wait
Apply a 10-second global implicit wait, then locate a button that
becomes available after a delay on the DemoQA dynamic-properties page.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    # Apply a 10-second implicit wait globally.
    driver.implicitly_wait(10)

    driver.get("https://demoqa.com/dynamic-properties")

    # This button becomes available after a delay.
    btn = driver.find_element(By.ID, "enableAfter")
    print("Button text:", btn.text)
finally:
    driver.quit()

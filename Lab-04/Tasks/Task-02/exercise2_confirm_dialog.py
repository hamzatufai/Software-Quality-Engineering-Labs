"""
Task-02: Exercise 2 — Confirm Dialog
A confirmation dialog provides OK and Cancel.
Uses dismiss() for Cancel and reads the page response.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    # Trigger the confirmation dialog.
    driver.find_element(By.ID, "confirmButton").click()

    # Wait until the alert exists, then switch to it.
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    confirm = driver.switch_to.alert

    print("Confirm text:", confirm.text)
    confirm.dismiss()  # Click Cancel

    # Read the page response after dismissing.
    result = driver.find_element(By.ID, "confirmResult")
    print("Page result:", result.text)
finally:
    driver.quit()

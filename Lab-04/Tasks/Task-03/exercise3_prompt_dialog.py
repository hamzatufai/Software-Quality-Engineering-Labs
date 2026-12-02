"""
Task-03: Exercise 3 — Prompt Dialog
A prompt dialog accepts text. Enter a value using send_keys(),
accept the dialog, and verify the response displayed on the webpage.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    # Trigger the prompt dialog.
    driver.find_element(By.ID, "promtButton").click()

    # Wait until the alert exists, then switch to it.
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    prompt = driver.switch_to.alert

    print("Prompt message:", prompt.text)

    # Enter a value into the prompt and accept it.
    prompt.send_keys("Hassan Raza")
    prompt.accept()

    # Verify the response displayed on the webpage.
    result = driver.find_element(By.ID, "promptResult")
    print("Prompt response:", result.text)
finally:
    driver.quit()

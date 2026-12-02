"""
Task-03: Lab Task 1 — Explicit Waits on Dynamic Buttons
Navigate to demoqa.com/dynamic-properties and use explicit waits
to interact with each dynamically enabled button:

Dynamic elements on that page:
- enableAfter    : button enabled after ~5 seconds
- colorChange    : text whose color changes every 0.5s
- visibleAfter   : element that appears after ~5 seconds
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 20)

    # 1. Button that becomes enabled after a delay — wait until clickable, then click
    btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    btn.click()
    print("enableAfter button: clicked after it became clickable.")

    # 2. Color-changing element — wait until visible
    color_elem = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )
    print("colorChange element: visible, text:", color_elem.text)

    # 3. Element that appears after a delay — wait until visible
    visible_elem = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )
    visible_elem.click()
    print("visibleAfter element: now visible, clicked successfully.")
finally:
    driver.quit()

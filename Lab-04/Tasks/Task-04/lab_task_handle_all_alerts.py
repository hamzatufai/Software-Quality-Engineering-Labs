"""
Task-04: Lab Tasks — Handle All Three Alert Types
1. Visit demoqa.com/alerts and handle all three alert types:
   simple alert, confirm, and prompt.
2. After dismissing a confirm dialog, capture and print the result
   text shown on the page.
3. Handle a prompt dialog by entering your name and verifying it
   appears in the response text.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")
    wait = WebDriverWait(driver, 10)

    # ---- 1a. Simple alert ----
    driver.find_element(By.ID, "alertButton").click()
    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Simple ALERT text:", alert.text)
    alert.accept()  # OK
    print("Simple alert accepted.\n")

    # ---- 2. Confirm dialog: dismiss and capture the page result ----
    driver.find_element(By.ID, "confirmButton").click()
    wait.until(EC.alert_is_present())
    confirm = driver.switch_to.alert
    print("CONFIRM text:", confirm.text)
    confirm.dismiss()  # Cancel
    result = driver.find_element(By.ID, "confirmResult")
    print("Confirm page result:", result.text)
    print("Confirm dismissed (Cancel chosen).\n")

    # ---- 3. Prompt dialog: enter your name and verify the response ----
    my_name = "Hassan Raza"
    driver.find_element(By.ID, "promtButton").click()
    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("PROMPT text:", prompt.text)
    prompt.send_keys(my_name)
    prompt.accept()
    prompt_result = driver.find_element(By.ID, "promptResult")
    prompt_text = prompt_result.text
    print("Prompt response:", prompt_text)

    # Verify the entered name appears in the response text
    if my_name in prompt_text:
        print("Verification passed: the entered name appears in the response.")
    else:
        print("Verification FAILED: the entered name is NOT in the response.")
finally:
    driver.quit()

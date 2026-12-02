"""
Task-05: Exercise 5 — Find Text Inputs with CSS Selector
1. Open a page that contains a form.
2. Use a CSS Selector to find all input elements of type 'text'.
3. Print the number of matching elements.
4. Print an identifying attribute for each matching element.
5. Close the browser.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_forms.asp")

# Find all input elements of type 'text' using a CSS Selector
text_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')

# Print the number of matching elements
print("Number of text inputs found:", len(text_inputs))

# Print an identifying attribute for each matching element
for i, inp in enumerate(text_inputs, start=1):
    print(f"Text input {i}: name={inp.get_attribute('name')} "
          f"id={inp.get_attribute('id')} placeholder={inp.get_attribute('placeholder')}")

# Close the browser
driver.quit()

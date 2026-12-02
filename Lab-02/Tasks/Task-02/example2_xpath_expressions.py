"""
Task-02: Example 2 — XPath Expressions
Demonstrates XPath locating by attributes, visible text, partial text,
and parent-child DOM relationships.

Note: The XPath expressions below follow the lab document examples.
A sandbox/forms page is used so each lookup is attempted safely.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

# Use a simple demo form page that contains inputs and anchors
driver.get("https://www.w3schools.com/html/html_forms.asp")

# Relative XPath (preferred)
elem = driver.find_element(By.XPATH, '//input[@name="firstname"]')
print("Relative XPath (attribute):", elem.get_attribute("name"))

# XPath with text()
try:
    link = driver.find_element(By.XPATH, '//a[text()="Try it Yourself"]')
    print("XPath with text():", link.text)
except Exception:
    print("XPath with text(): no exact-match link found on this page")

# XPath with contains()
link2 = driver.find_element(By.XPATH, '//a[contains(text(),"Try")]')
print("XPath with contains():", link2.text)

# XPath — parent-child
# Locate a <span> directly inside a div (example of parent-child step)
try:
    child = driver.find_element(By.XPATH, '//div[@id="main"]/h1/span')
    print("XPath parent-child:", child.text)
except Exception:
    print("XPath parent-child: no such direct child on this page")

driver.quit()

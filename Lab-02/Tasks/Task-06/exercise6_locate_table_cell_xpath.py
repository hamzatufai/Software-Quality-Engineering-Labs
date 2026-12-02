"""
Task-06: Exercise 6 — Locate a Table Cell with XPath
1. Open a web page containing an HTML table.
2. Write an XPath expression to locate the 2nd <td> element inside the 3rd <tr>.
3. Use find_element() with the XPath expression.
4. Print the located cell's text.
5. Close the browser.

Page used: W3Schools HTML tables page — its first example table
has multiple rows and columns, matching the lab requirement.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_tables.asp")

# XPath: 2nd <td> inside the 3rd <tr> of a table body row
cell = driver.find_element(By.XPATH, "(//tr)[3]/td[2]")

# Print the located cell's text
print("Located cell text:", cell.text)

# Close the browser
driver.quit()

# Task-01: Example 1 — Expected Result

| Step | Locator / Action | Expected Result |
|------|------------------|-----------------|
| 1 | Open W3Schools HTML forms page | The page loads in Chrome. |
| 2 | By.ID with 'fname' | Finds matching element and prints its placeholder attribute. |
| 3 | By.TAG_NAME with 'a' | Finds links and prints their total count. |
| 4 | By.CSS_SELECTOR with `input[type='submit']` | Finds submit input and prints its value attribute. |
| 5 | driver.quit() | The browser session closes. |

**Expected behavior:** The script prints the placeholder attribute, total number of anchor elements found, and submit input value. Exact output may vary if the page changes.

**Sample console output:**

```text
Found by ID: First name
Total links on page: <number>
Button found: Submit
```

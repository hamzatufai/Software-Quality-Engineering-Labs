# Task-03: Exercise 3 — Count Links on Wikipedia — Expected Result

| Step | Locator / Action | Expected Result |
|------|------------------|-----------------|
| 1 | Open Wikipedia homepage | The page loads in Chrome. |
| 2 | By.TAG_NAME with 'a' (find_elements) | All anchor elements on the page are collected into a list. |
| 3 | Print total | The console displays the total number of links found. |
| 4 | driver.quit() | The browser session closes. |

**Sample console output:**

```text
Total links on Wikipedia homepage: <number, e.g. 70+>
```

The exact count varies with the live page.

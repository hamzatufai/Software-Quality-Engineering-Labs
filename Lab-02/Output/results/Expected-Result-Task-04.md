# Task-04: Exercise 4 — Locate a Username Field — Expected Result

| Step | Locator Strategy | Expected Result |
|------|------------------|-----------------|
| 1 | Open a login page | The page loads in Chrome. |
| 2 | By.ID | The username field is found; a confirmation message is printed. |
| 3 | By.NAME | The username field is found; a confirmation message is printed. |
| 4 | By.CSS_SELECTOR | The username field is found; a confirmation message is printed. |
| 5 | By.XPATH (extra, exceeds "at least three") | The username field is found; a confirmation message is printed. |
| 6 | driver.quit() | The browser session closes. |

**Sample console output:**

```text
Located username field by ID.
Located username field by NAME.
Located username field by CSS Selector.
Located username field by XPath.
```

No `NoSuchElementException` should occur — all four strategies resolve to the same field.

# Task-05: Exercise 5 — Find Text Inputs with CSS Selector — Expected Result

| Step | Locator / Action | Expected Result |
|------|------------------|-----------------|
| 1 | Open a page containing a form | The page loads in Chrome. |
| 2 | By.CSS_SELECTOR with `input[type="text"]` (find_elements) | All text-type inputs are collected into a list. |
| 3 | Print the number | The console displays the count of matching elements. |
| 4 | Print identifying attributes | For each match, the name / id / placeholder attribute is printed. |
| 5 | driver.quit() | The browser session closes. |

**Sample console output:**

```text
Number of text inputs found: <number>
Text input 1: name=... id=... placeholder=...
```

The count and attributes depend on the live page's form.

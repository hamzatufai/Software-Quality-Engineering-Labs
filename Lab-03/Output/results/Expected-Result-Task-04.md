# Task-04: Exercise 4 — Checkbox State Verification — Expected Result

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open a page containing a checkbox | The page loads in Chrome. |
| 2 | Record initial state with is_selected() | The initial state is printed (True or False — never assumed). |
| 3 | Click once | The state flips; the new state is the opposite of the initial. |
| 4 | Click again | The state flips back and equals the initial state. |
| 5 | Compare and print | The script states whether the checkbox returned to its original state. |
| 6 | driver.quit() | The browser session closes. |

**Sample console output (if initially unchecked):**

```text
Initial state: False
After first click: True
After second click: False
Checkbox returned to its original state.
```

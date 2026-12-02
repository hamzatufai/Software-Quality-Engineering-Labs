# Task-01: Exercise 1 — Simple Alert — Expected Result

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open https://demoqa.com/alerts | The page loads in Chrome. |
| 2 | Click the button (id `alertButton`) | A simple JavaScript alert appears. |
| 3 | Wait with `EC.alert_is_present()` and switch | The script switches to the alert context. |
| 4 | Print `alert.text` | The console shows the alert message. |
| 5 | `alert.accept()` (OK) | The alert closes; "Alert accepted." is printed. |
| 6 | driver.quit() | The browser session closes. |

**Sample console output:**

```text
Alert text: You clicked a button
Alert accepted.
```

Note: the alert is not an HTML element — the OK button is not located with find_element().

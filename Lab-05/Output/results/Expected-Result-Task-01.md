# Task-01: Exercise 1 — Implicit Wait — Expected Result

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Set `driver.implicitly_wait(10)` | A 10-second global implicit wait is applied to all find_element calls. |
| 2 | Open https://demoqa.com/dynamic-properties | The page loads in Chrome. |
| 3 | `find_element(By.ID, "enableAfter")` | Selenium polls the DOM; the locate succeeds once the button becomes available (~5s), well within the 10s timeout. |
| 4 | Print the button text | "Button text: Text has changed" (or current button text) is printed. |
| 5 | driver.quit() | The browser session closes. |

**Sample console output:**

```text
Button text: <text of the enableAfter button>
```

No TimeoutException or NoSuchElementException occurs because the implicit wait covers the delay.

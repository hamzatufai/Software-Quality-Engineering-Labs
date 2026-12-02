# Task-03: Lab Task 1 — Explicit Waits on Dynamic Buttons — Expected Result

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open https://demoqa.com/dynamic-properties | The page loads in Chrome. |
| 2 | Wait for `enableAfter` to be clickable | The button is clicked once it becomes enabled (~5 seconds). |
| 3 | Wait for `colorChange` to be visible | Its text is printed. |
| 4 | Wait for `visibleAfter` to be visible | The element appears (~5 seconds); clicking it succeeds. |
| 5 | driver.quit() | The browser session closes. |

**Sample console output:**

```text
enableAfter button: clicked after it became clickable.
colorChange element: visible, text: <text>
visibleAfter element: now visible, clicked successfully.
```

TimeoutException would indicate the expected condition never became true within 20 seconds — confirm locator and page state.

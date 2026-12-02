# Task-02: Exercise 2 — Explicit Wait with Expected Conditions — Expected Result

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open https://demoqa.com/dynamic-properties | The page loads in Chrome. |
| 2 | `EC.element_to_be_clickable` on `enableAfter` | The wait returns as soon as the button is visible and enabled; the button is clicked. |
| 3 | Print confirmation | "Button clicked after it became clickable." is printed. |
| 4 | `EC.visibility_of_element_located` on `colorChange` | The wait returns when the element is in the DOM and visible. |
| 5 | Print the element text | "Color change element visible: <text>" is printed. |
| 6 | driver.quit() | The browser session closes. |

**Sample console output:**

```text
Button clicked after it became clickable.
Color change element visible: <text of the colorChange element>
```

Implicit and explicit waits are not mixed in the same session.

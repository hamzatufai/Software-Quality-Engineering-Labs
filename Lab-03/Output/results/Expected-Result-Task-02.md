# Task-02: Example 2 — Checkboxes and Radio Buttons — Expected Result

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open a form page with checkbox and radio elements | The page loads in Chrome. |
| 2 | Check checkbox state with is_selected() | The current (initial) state is printed — no assumption. |
| 3 | Click the checkbox | The state flips; the new state is printed and verified. |
| 4 | Select a radio option by value | The radio is selected; is_selected() returns True. |
| 5 | driver.quit() | The browser session closes. |

**Sample console output:**

```text
Checkbox selected before click: False
Checkbox selected after click: True
Radio 'two' selected: True
```

If a direct click is intercepted because the input is visually hidden, its associated label may be clickable. Confirm the resulting state with is_selected().

# Task-05: Exercise 5 — Radio Button Selection — Expected Result

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open a page with a radio group | The page loads in Chrome. |
| 2 | Select the first group option | It becomes selected; verified with is_selected() (True). The other option (False). |
| 3 | Select the second group option | It becomes selected (True); the first becomes deselected (False). |
| 4 | Count selected radios in the group | Exactly 1 is printed — only one option in the same group stays selected. |
| 5 | driver.quit() | The browser session closes. |

**Sample console output:**

```text
Radio 'one' selected: True
Radio 'two' selected: False
----------------------------------------
After selecting 'two':
Radio 'one' selected: False
Radio 'two' selected: True
Number of radios selected in the group: 1
```

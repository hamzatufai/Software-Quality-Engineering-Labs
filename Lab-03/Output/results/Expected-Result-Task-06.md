# Task-06: Exercise 6 — Dropdown Selection — Expected Result

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open a page with a standard HTML select dropdown | The page loads in Chrome. |
| 2 | select_by_visible_text() | The chosen option's text is printed as the selected option. |
| 3 | select_by_index() | Only the option at that index becomes selected; its text is printed. |
| 4 | select_by_value() | The option with that value attribute becomes selected; its text is printed. |
| 5 | driver.quit() | The browser session closes. |

**Sample console output:**

```text
By visible text -> Two
By index        -> <option text at index 3>
By value        -> <option text whose value="1">
```

The option text and value must exist in the current dropdown HTML. Select works with standard HTML select elements, not custom dropdown widgets.

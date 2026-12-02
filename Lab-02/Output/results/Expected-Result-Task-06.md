# Task-06: Exercise 6 — Locate a Table Cell with XPath — Expected Result

| Step | Locator / Action | Expected Result |
|------|------------------|-----------------|
| 1 | Open a page containing an HTML table | The page loads in Chrome. |
| 2 | XPath `(//tr)[3]/td[2]` | The 2nd `<td>` element inside the 3rd `<tr>` is located. |
| 3 | find_element() with the XPath | A single matching element is returned. |
| 4 | Print the cell's text | The console displays the text of the located cell. |
| 5 | driver.quit() | The browser session closes. |

**Sample console output:**

```text
Located cell text: <text of the 3rd row's 2nd column>
```

# Task-02: Example 2 — XPath Expressions — Expected Result

| Step | XPath Expression | Expected Result |
|------|------------------|-----------------|
| 1 | Relative XPath `//input[@name="..."]` | Locates the input by its name attribute and prints it. |
| 2 | XPath with `text()` | Locates the anchor with exact visible text and prints it. |
| 3 | XPath with `contains()` | Locates the anchor whose text partially matches and prints it. |
| 4 | XPath parent-child `//div[@class="..."]/...` | Locates a directly nested child element and prints it. If the page has no such direct child, a message is printed instead of raising an error. |
| 5 | driver.quit() | The browser session closes. |

**Expected behavior:** Each XPath lookup succeeds and prints the located element's attribute or text. Not-found lookups print a note instead of crashing.

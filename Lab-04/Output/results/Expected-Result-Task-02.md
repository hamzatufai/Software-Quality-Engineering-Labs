# Task-02: Exercise 2 — Confirm Dialog — Expected Result

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open https://demoqa.com/alerts | The page loads in Chrome. |
| 2 | Click the button (id `confirmButton`) | A confirmation dialog with OK and Cancel appears. |
| 3 | Print `confirm.text` | The console shows the confirm message. |
| 4 | `confirm.dismiss()` (Cancel) | The dialog closes without accepting. |
| 5 | Read the page response (id `confirmResult`) | The page displays the cancel response text. |
| 6 | driver.quit() | The browser session closes. |

**Sample console output:**

```text
Confirm text: Do you confirm action?
Page result: You selected Cancel
```

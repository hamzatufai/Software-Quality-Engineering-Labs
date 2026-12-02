# Task-04: Lab Tasks — Handle All Three Alert Types — Expected Result

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open https://demoqa.com/alerts | The page loads in Chrome. |
| 2 | Handle the simple alert — read and `accept()` | Alert text printed; alert closed via OK. |
| 3 | Handle the confirm dialog — `dismiss()` and read id `confirmResult` | Confirm text printed; the page result showing "Cancel" is captured and printed. |
| 4 | Handle the prompt dialog — send the name, `accept()` and read id `promptResult` | The response text contains the entered name. |
| 5 | Verify the name appears in the response | "Verification passed" is printed. |
| 6 | driver.quit() | The browser session closes. |

**Sample console output:**

```text
Simple ALERT text: You clicked a button
Simple alert accepted.

CONFIRM text: Do you confirm action?
Confirm page result: You selected Cancel
Confirm dismissed (Cancel chosen).

PROMPT text: Please enter your name
Prompt response: You have entered 'Hassan Raza' ...You entered "Hassan Raza"
Verification passed: the entered name appears in the response.
```

Troubleshooting notes: use `EC.alert_is_present()` before switching (NoAlertPresentException); never locate dialog buttons with find_element().

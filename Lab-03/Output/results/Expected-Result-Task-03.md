# Task-03: Exercise 3 — Registration Form Basics — Expected Result

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open the DemoQA practice form | The form page loads in Chrome. |
| 2 | Fill first name, last name, email via suitable locators | The text fields contain the typed values. |
| 3 | Select a gender option (click its label) | The radio is selected (clickable label avoids click-intercept problems). |
| 4 | Enter a mobile number | The mobile field contains the typed value. |
| 5 | Verify entered values | The console prints each stored value and the gender state. |
| 6 | driver.quit() | The browser session closes. |

**Sample console output:**

```text
First name: Ali
Last name: Khan
Email: ali.khan@example.com
Mobile: 03001234567
Gender selected: True
```

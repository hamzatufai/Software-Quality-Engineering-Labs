# Task-03: Exercise 3 — Prompt Dialog — Expected Result

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open https://demoqa.com/alerts | The page loads in Chrome. |
| 2 | Click the button (id `promtButton`) | A prompt dialog with a text input appears. |
| 3 | Print `prompt.text` | The console shows the prompt message. |
| 4 | `prompt.send_keys("Hassan Raza")` | The typed value appears in the prompt input. |
| 5 | `prompt.accept()` | The dialog closes with the entered text. |
| 6 | Read the page response (id `promptResult`) | The response on the page contains the entered name. |
| 7 | driver.quit() | The browser session closes. |

**Sample console output:**

```text
Prompt message: Please enter your name
Prompt response: You have entered 'Hassan Raza' ...You entered "Hassan Raza"
```

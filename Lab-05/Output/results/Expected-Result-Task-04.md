# Task-04: Lab Task 2 — Implicit vs Explicit Wait Comparison — Expected Result

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Run a session with a 10s implicit wait; time locating `enableAfter` | The locate succeeds after roughly the ~5s page delay; elapsed time is printed. |
| 2 | Run a separate session with an explicit `EC.element_to_be_clickable` wait for the same element; time it | The condition becomes true after roughly the same ~5s delay; elapsed time is printed. |
| 3 | Print the comparison | Both elapsed times are shown, plus an explanation of the behavioral difference. |

**Sample console output:**

```text
[ Implicit Wait ]
  Element located after: ~5.xx seconds
  Button text: <text>
  Button enabled: True

[ Explicit Wait ]
  Element clickable after: ~5.xx seconds
  Button text: <text>
  Button enabled: True

=== Comparison ===
Implicit wait took: ~5.xx seconds
Explicit wait took: ~5.xx seconds
Both waited roughly the same amount (~5s page delay); the explicit
wait is preferred because it targets a precise condition instead of
being a global polling setting for every find_element call.
```

**Brief comparison of observed behavior (for submission):**
Each browser opens the same delayed element, so both waits spend roughly the same ~5 seconds resolving it. The difference is *how* they wait: the implicit wait is a global polling setting applied to every find_element call, while the explicit wait returns the moment one precise condition (clickable) is satisfied and can be scoped to a single element. Mixing the two in one session is avoided because their combined timing is hard to predict.

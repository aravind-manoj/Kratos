---
name: command_injection_testing
description: Low-impact validation of operating-system command injection in assigned inputs
---

# Command Injection Testing

Use this skill only when the assigned feature plausibly passes input to an
operating-system command. Keep all checks scoped and non-destructive.

## Test Sequence

1. Establish the normal request and identify the input under test.
2. Use a harmless output marker or a bounded timing comparison only when the
   assignment permits it. Change one metacharacter or encoding at a time.
3. Compare against a control request and repeat once to rule out normal timing
   variation.
4. Confirm that the input is interpreted as command syntax and report only the
   demonstrated effect.

Do not read or modify files, spawn shells, establish network connections,
access secrets, or use persistence. If safe proof cannot establish execution,
report the evidence gap instead of escalating the payload.

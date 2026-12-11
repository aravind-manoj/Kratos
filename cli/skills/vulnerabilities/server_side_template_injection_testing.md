---
name: server_side_template_injection_testing
description: Harmless expression-based detection and validation of server-side template injection
---

# Server-Side Template Injection Testing

Use this skill for assigned inputs that may be evaluated by a server-side
template engine. Keep probes harmless and avoid attempts to escape a sandbox.

## Test Sequence

1. Record the ordinary rendering of the input and identify the output context.
2. Try a simple arithmetic expression appropriate to the suspected syntax,
   such as `{{7*7}}`, and compare it with literal text and a negative control.
3. Repeat only with a small number of syntax variants if the application gives
   evidence of a specific template engine.
4. Confirm server-side evaluation from a reproducible output difference.

Do not access runtime objects, environment variables, files, or operating-system
commands. Report the affected field, evidence of evaluation, and proof limits.

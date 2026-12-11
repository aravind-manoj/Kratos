---
name: injection_testing
description: Focused testing for SQL, command, template, and browser-context injection with controlled inputs
---

# Injection Testing

Select a likely input-to-interpreter path from the assigned task. A special
character or server error alone does not prove injection.

## Controlled Test Sequence

1. Record a normal input and its response.
2. Make one small syntax change suited to the suspected interpreter.
3. Compare matched positive and negative conditions when a Boolean behavior
   is relevant. Keep all other request fields and the account fixed.
4. Confirm the input reaches the suspected sink and causes an observable,
   security-relevant change.
5. Stop when the issue is confirmed or the available evidence cannot establish
   the path. Record that limitation instead of spraying unrelated payloads.

## Choose the Right Context

- **SQL or query language:** test values in the field that is actually used by
  the query. A generic database error is a lead; demonstrate a controlled
  result difference or unauthorized data access using test data.
- **Command or argument parsing:** determine whether input becomes a shell
  string or a structured argument. Prefer non-destructive markers and inspect
  the exact argument boundary where possible.
- **Template evaluation:** use a harmless expression whose expected output is
  distinguishable from literal text. Confirm server-side evaluation rather
  than client-side rendering.
- **Browser output:** identify the HTML, attribute, URL, JavaScript, or CSS
  context. Use a benign marker and confirm whether the browser interprets it.

Avoid destructive commands, data modification outside supplied test records,
large payload sprays, and timing-based checks that could degrade service.
Report the input, context, control case, response evidence, and impact.

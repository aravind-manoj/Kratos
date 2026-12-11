---
name: cross_site_scripting_testing
description: Context-aware validation of reflected, stored, and DOM-based cross-site scripting
---

# Cross-Site Scripting Testing

Use only assigned pages and test accounts. Determine where the input is
rendered before choosing a harmless marker; a reflected string or HTML
rendering by itself does not establish script execution.

## Test Sequence

1. Record the input, normal output, user/session, and rendering context.
2. Trace reflected or stored values into HTML text, attributes, URLs, scripts,
   styles, or client-side DOM sinks.
3. Use a unique benign marker and minimal context-breaking characters. If
   permitted by the assignment, confirm execution with a local visible action
   that does not access or transmit user data.
4. Check stored values only in the intended test workflow and confirm which
   users or roles can view them.
5. Distinguish script execution from markup injection and report the affected
   context, reproduction steps, and evidence.

Do not collect cookies, credentials, or other user data; do not send payloads to
third-party destinations.

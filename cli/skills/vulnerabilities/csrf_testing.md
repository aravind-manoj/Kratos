---
name: csrf_testing
description: Scoped CSRF checks for state-changing actions using test sessions and disposable records
---

# Cross-Site Request Forgery Testing

Use only assigned state-changing actions and test accounts. Do not trigger
password recovery, external messages, purchases, or other real-world effects.

## Test Sequence

1. Identify a state-changing request and record its normal authenticated form.
2. Check how the server validates anti-CSRF tokens, Origin/Referer, content
   type, and cookie attributes.
3. With a disposable test record, make a controlled request missing or
   mismatching one defense at a time.
4. Confirm whether the browser's ambient session alone is sufficient to cause
   the change; a permissive CORS header alone is not proof of CSRF.
5. Restore test state when authorized and report the exact boundary tested.

---
name: sql_injection_testing
description: Focused SQL injection validation through controlled, low-volume input and matched response comparisons
---

# SQL Injection Testing

Use this skill only for assigned inputs that may reach a database query. Stay
within the target and accounts provided by the coordinator.

## Test Sequence

1. Record a normal request and response, including the exact input and session.
2. Change one syntax feature at a time with a harmless quote or type boundary.
3. When behavior appears conditional, compare matched true and false conditions
   while holding all other request fields constant.
4. Confirm the input changes query behavior; an error or unusual status alone
   is not proof of exploitable SQL injection.
5. Stop once impact is established or the available evidence is inconclusive.

Do not enumerate or extract data, read or write server files, invoke database
operating-system features, or use out-of-band callbacks. Report the request,
response difference, database evidence, and any proof gap.

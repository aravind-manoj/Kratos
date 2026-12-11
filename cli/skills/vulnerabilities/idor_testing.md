---
name: idor_testing
description: Object-level authorization testing with coordinator-provided test identities and records
---

# Object-Level Authorization Testing

Use only test identities and records explicitly supplied for the assessment.
Never guess identifiers to access real users' data.

## Test Sequence

1. Map each test identity to records it owns and actions it is expected to use.
2. Capture a successful baseline request for an owned record.
3. Change only the object identifier to a second coordinator-provided test
   record and compare the response and resulting state.
4. Check reads and writes separately; prove a write only on disposable test
   data and restore it when the assignment allows.
5. Report the identities, ownership relation, request difference, and
   demonstrated impact without including unnecessary personal data.

---
name: mass_assignment_testing
description: Field-level authorization testing for writable API and model properties
---

# Mass Assignment Testing

Use this skill for assigned create or update operations where client fields may
be bound directly to server-side models. Use only disposable test records.

## Test Sequence

1. Record the accepted request schema and the fields the test role may change.
2. Add one plausible protected field at a time, such as an ownership, role, or
   status field, using a harmless value.
3. Read the test record back through its normal authorized endpoint and verify
   whether the protected field changed.
4. Distinguish ignored fields from hidden response fields; do not infer a write
   from the request being accepted.
5. Restore the test record when authorized and include before/after evidence.

Do not modify real user or administrator records.

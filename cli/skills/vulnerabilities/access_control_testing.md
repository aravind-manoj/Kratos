---
name: access_control_testing
description: Evidence-based testing of authentication, object ownership, role boundaries, and privileged actions
---

# Access Control Testing

Use this skill when the assignment concerns authentication or authorization.
Only use accounts, roles, and records supplied for the assessment.

## Build a Small Access Matrix

List the relevant identities, roles, objects, and actions. For each check,
record the expected permission and the normal response before changing the
identity or object reference.

Test separately:

- **Authentication:** whether a protected action works without a valid session.
- **Object authorization:** whether one user can read or modify another test
  user's object.
- **Function authorization:** whether a lower-privilege role can invoke an
  administrative action.
- **Field authorization:** whether a role can read or change sensitive fields
  through direct API requests.
- **State transitions:** whether a restricted operation can be skipped or
  reordered while preserving valid ownership and scope.

## Method

1. Capture a successful request as the authorized owner or role.
2. Repeat it with one changed identity, object ID, method, or field at a time.
3. Use a known test object for the second identity so the result is observable
   without accessing unrelated data.
4. Compare status, body, and resulting state. Confirm writes by rereading the
   same in-scope test object.
5. Report only when the server allows an action or reveals data beyond the
   expected permission. Include the role, object, request difference, and
   demonstrated impact.

Do not brute-force identifiers or credentials. If a second role or test record
is unavailable, report that evidence gap.

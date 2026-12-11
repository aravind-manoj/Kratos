---
name: broken_function_authorization_testing
description: Function-level authorization checks across explicitly supplied roles and actions
---

# Function-Level Authorization Testing

Use only the test roles and actions provided by the coordinator. Focus on
whether the server enforces permission for the operation itself.

## Test Sequence

1. Build a small role-by-action matrix from the assigned endpoints or features.
2. Establish the expected response with the intended role, if available.
3. Repeat the same request with a lower-privilege test identity, changing only
   its credentials or session.
4. Include unauthenticated access only for actions expected to require login.
5. For state changes, use disposable test records and avoid destructive
   operations unless specifically authorized.

Report the role, action, expected boundary, actual response, and evidence.
Client-side visibility or a hidden UI control is not proof of server-side
authorization.

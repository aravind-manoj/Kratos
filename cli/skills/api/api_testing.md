---
name: api_testing
description: Testing API schemas, authentication, authorization, state changes, and input validation
---

# API Testing

Use this playbook for an API, schema, or endpoint family assigned by the
coordinator. Keep requests within the supplied base URL, accounts, and data.

## Map the Contract

1. Identify the API base path, versions, methods, content types, and available
   documentation or schema.
2. Build a route and operation list from the supplied schema and observed
   application behavior. Record authentication requirements and response
   shapes.
3. Establish normal responses for representative read and state-changing
   operations before varying inputs.

## Test Boundaries

- Check authentication requirements and authorization per object, field, and
  action. A valid session does not imply access to every object.
- Compare roles and ownership using only accounts and records supplied for the
  assessment. Do not enumerate or expose unrelated user data.
- Test required fields, types, bounds, nested objects, unknown fields, and
  alternate content types with one controlled change at a time.
- Check method handling, pagination, filtering, version differences, and
  idempotency where these affect access or state.
- For GraphQL, inspect schema visibility and test authorization at resolvers,
  including nested and batched operations when in scope.
- Observe rate limits with a small number of requests; do not run high-volume
  load tests.

## Evidence

Keep the request method, path, headers, body, account role, response, and
control case. Explain the unauthorized data or action demonstrated. If
credentials or representative records are missing, report that as a proof gap.

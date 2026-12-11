---
name: api_spec_testing
description: Operation-by-operation API testing from an assigned OpenAPI, Swagger, or collection specification
---

# API Specification Testing

Use this skill when the assignment includes an API schema or request
collection. Test only its authorized base URL and supplied credentials.

## Build and Test the Inventory

1. Read the specification and list each operation, path, parameters, request
   body, and declared authentication requirement.
2. Establish a normal request for each prioritized operation before testing
   changes. Keep a checklist so completed coverage is clear.
3. Prioritize ownership and role boundaries, state changes, sensitive exports,
   authentication, and fields that could affect authorization.
4. Test each operation with one focused change at a time. Use separate
   coordinator-provided test identities for object and role comparisons.
5. Use only disposable records for writes. Do not infer a vulnerability from
   an undocumented method or server error alone.

Report the operations covered, evidence for each confirmed issue, and any
operations or schema features that could not be exercised.

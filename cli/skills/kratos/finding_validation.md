---
name: finding_validation
description: Reproduce a specific security candidate, test its controls, and report only impact supported by evidence
---

# Finding Validation

Use this skill when the main agent assigns a specific vulnerability candidate
or asks you to independently confirm another agent's result.

## Validate the Candidate

1. Identify the exact target, affected component, suspected weakness, and
   claimed impact from the assignment. Do not broaden the task into unrelated
   testing.
2. Reproduce the normal behavior first. Record the identity, role, request,
   state, and response needed to interpret the candidate.
3. Repeat the candidate action with the smallest controlled change. Keep a
   control case so the difference is attributable to the tested condition.
4. Verify the full path to impact. For access-control issues, use only
   in-scope test identities and data. For injection, show the input reaches the
   relevant interpreter and changes behavior. For information exposure, show
   the data is restricted and accessible beyond the intended boundary.
5. Test the claimed mitigation or control on the same path. A control that
   protects a sibling route or a different role does not close the candidate.

## Decide and Report

- **Confirmed:** Reproduction and security impact are both supported by
  observed evidence. Call `report_finding` with concise reproduction steps,
  affected scope, impact, and remediation.
- **Not reproduced:** State the exact test performed and the observed result.
  Do not claim the issue is impossible unless you identify the specific control
  that blocked it on the tested path.
- **Proof gap:** If access, test data, or environment is missing, report the
  blocker and the next evidence needed. Do not turn a blocked check into a
  clean result.

Finish with `report_to_main`, including the decision, evidence collected, and
any remaining uncertainty.

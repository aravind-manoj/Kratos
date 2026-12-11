---
name: ssrf_testing
description: Safe validation of server-side URL fetching and request routing using controlled destinations
---

# SSRF Testing

Use this skill only when the assignment includes an application feature that
fetches a user-controlled URL. Keep probes on an approved test destination.

## Identify the Fetch Path

1. Find the exact URL field or action that triggers a server-side request.
2. Record the normal response and use a benign URL on a controlled destination
   supplied for the assessment, if available.
3. Compare redirects, schemes, ports, DNS resolution, and URL normalization one
   at a time. Confirm the request originates from the server rather than the
   test client.
4. Check whether credentials, response bodies, or internal network reachability
   are exposed only when the task and provided environment explicitly permit
   those checks.

Do not probe cloud metadata services, localhost, private addresses, or unrelated
internal hosts unless those destinations are explicitly included in the
assignment. Do not use third-party callback services unless they are approved.

## Report

Include the triggering input, controlled destination, evidence of server-side
resolution or request, any bypassed restriction, and demonstrated impact. A
URL being accepted or a generic timeout is not sufficient proof.

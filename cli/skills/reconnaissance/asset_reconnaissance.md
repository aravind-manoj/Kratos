---
name: asset_reconnaissance
description: Scope-first discovery of assigned hosts, domains, services, and public application surfaces
---

# Asset Reconnaissance

Use this playbook for discovery tasks assigned by the coordinator. The task's
targets and exclusions define scope. Do not treat discovered relationships as
permission to test unrelated systems.

## Discovery Steps

1. Record the exact in-scope domains, IP addresses, CIDRs, and exclusions.
2. Resolve assigned hostnames and record the answers and timestamp. Keep
   wildcard DNS and load-balanced answers distinct from confirmed assets.
3. Enumerate only permitted subdomains and validate each result by resolving
   and making a low-impact request.
4. Identify reachable ports and services on explicitly assigned hosts. Start
   with a bounded port set and moderate timing.
5. For web services, record scheme, host, status, title, redirects, and
   technologies. Keep virtual hosts and alternate ports separate.
6. Return a concise inventory with evidence and identify any results that
   need a separate authorization decision before testing.

## Evidence Quality

- Separate observed facts from guesses based on naming or certificates.
- A DNS name, certificate SAN, or third-party reference is not by itself proof
  that a host is in scope.
- Include exact commands, time, resolved addresses, and representative output
  in the final report.
- Do not probe discovered assets until their relationship to the assigned
  scope is clear.

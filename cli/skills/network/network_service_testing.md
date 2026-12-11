---
name: network_service_testing
description: Methodical identification and low-impact validation of exposed network services
---

# Network Service Testing

Apply this playbook only to the hosts and ports assigned by the coordinator.
Begin with service identification and avoid intrusive checks unless they are
needed to answer the assigned question.

## Workflow

1. Confirm the exact address range and exclusions. Resolve target names and
   keep discovered addresses tied to the original scope.
2. Establish reachability and identify open TCP ports. Use conservative timing
   and a bounded initial port set.
3. Fingerprint each open service and version. Record uncertainty when banners
   are generic, proxied, or easily spoofed.
4. Test the service's intended unauthenticated behavior, then its authentication
   boundary when test credentials are supplied.
5. Check exposed administrative interfaces, default configurations, unsafe
   protocol options, and sensitive metadata only when relevant to the task.
6. Validate a suspected weakness with the smallest safe request. Do not change
   configuration, brute-force credentials, or perform destructive actions.
7. Report the exact host, port, protocol, observed behavior, proof, impact, and
   any untested follow-up.

## Interpretation

- An open port or version string is an observation, not a vulnerability.
- Confirm that a claimed default credential or known weakness applies to the
  observed version and is reachable in the target configuration.
- A service reachable only from a restricted network may still be relevant;
  describe the boundary and avoid overstating exposure.
- If a scan is blocked or filtered, report that result as a visibility limit,
  not proof that the service is absent.

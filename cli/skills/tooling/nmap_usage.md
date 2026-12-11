---
name: nmap_usage
description: Bounded Nmap host, port, and service discovery for explicitly assigned targets
---

# Nmap Usage

Use Nmap only against addresses and ports included in the assigned scope.
Check the installed version and available flags before using version-specific
options.

## Practical Sequence

1. Start with a bounded TCP scan, for example:
   `nmap -Pn -sT --top-ports 1000 -T3 <in-scope-host>`
2. Follow open ports with service detection:
   `nmap -Pn -sT -sV -p <open-ports> -T3 <in-scope-host>`
3. Add a small set of relevant NSE checks only when the service and task
   justify them. Review the exact scripts before running them.
4. Save output to a task-specific file and include the command and scan time
   in the report.

## Limits

- Do not scan outside the given CIDR or hostname list.
- Avoid aggressive timing, broad UDP scans, brute-force scripts, exploit
  scripts, and denial-of-service checks unless explicitly assigned and safe.
- Interpret `filtered` and `open|filtered` as inconclusive reachability.
- Confirm important findings with a direct, low-impact service interaction.

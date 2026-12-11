---
name: httpx_usage
description: Safe HTTP probing and inventory with ProjectDiscovery httpx on scoped web targets
---

# ProjectDiscovery httpx Usage

This playbook refers to the ProjectDiscovery `httpx` command, not the Python
HTTPX package. Confirm which binary is installed with `command -v httpx` and
`httpx -version` before using it.

Use only the assigned host list. Begin with a small inventory request such as:

`httpx -l in-scope-hosts.txt -status-code -title -tech-detect -location -rate 10`

Keep the input file limited to assigned hosts. Save output and preserve the
command line. Follow redirects only when the destination remains in scope.

An HTTP status, title, or technology guess is an inventory observation. Verify
any security conclusion with the application's actual behavior and a
reproducible request.

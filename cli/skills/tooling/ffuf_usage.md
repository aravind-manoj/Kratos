---
name: ffuf_usage
description: Low-rate web content and parameter discovery with bounded wordlists and scoped URLs
---

# ffuf Usage

Use `ffuf` for focused discovery on an assigned web host. Confirm the URL and
all redirects are within scope, select a small relevant wordlist, and keep the
request rate low.

Example route discovery:

`ffuf -w <small-wordlist> -u https://<in-scope-host>/FUZZ -rate 10 -ac -of json -o ffuf-results.json`

For parameter-name discovery, use only a known in-scope route and a bounded
wordlist. Record the filters and matchers used so results can be reproduced.

- Do not use recursive scans, high concurrency, or large wordlists by default.
- Stop if the target returns rate-limit responses, errors, or signs of load.
- A discovered path is not a vulnerability. Verify access controls and actual
  data or behavior before reporting impact.

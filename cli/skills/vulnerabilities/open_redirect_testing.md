---
name: open_redirect_testing
description: Redirect destination validation for assigned web flows and parameters
---

# Open Redirect Testing

Use only assigned redirect parameters and test flows. A redirect to an
unapproved host can affect users even when no data is exposed.

## Test Sequence

1. Record the normal destination and identify where the destination is
   validated or normalized.
2. Try a small set of controlled variations: absolute versus relative URLs,
   scheme changes, encoded separators, and misleading host suffixes.
3. Confirm the final browser destination without following it into an
   out-of-scope site.
4. For login or OAuth flows, do not use real credentials or tokens; report the
   redirect boundary without attempting token capture.
5. Include the input, final Location/destination, and any allowlist behavior.

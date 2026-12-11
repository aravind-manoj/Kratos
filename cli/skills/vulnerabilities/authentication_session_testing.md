---
name: authentication_session_testing
description: Low-volume checks of login, recovery, MFA, session lifecycle, and cookie protections
---

# Authentication and Session Testing

Use only accounts and recovery channels supplied for the assessment. Keep
attempt counts low and do not lock out users or trigger real recovery messages
without explicit task instructions.

## Check the Lifecycle

- Compare protected endpoints with no session, an invalid session, an expired
  session, and a valid test session.
- Verify logout invalidates the same session at the server, not only in the
  browser.
- Check that privilege changes, password changes, and account recovery
  invalidate or rotate affected sessions when expected.
- Inspect cookie `Secure`, `HttpOnly`, and `SameSite` attributes and whether
  sensitive tokens appear in URLs or client-visible storage.
- Review recovery and MFA flows for identity binding, replay, and state
  transitions using a supplied test account.
- Assess rate controls with only a few attempts. Do not perform credential
  stuffing or password spraying.

## Evidence

Record the test account, session state, request, response, and observable
effect. Report a finding only when an authentication or session boundary is
actually bypassed or weakened; missing hardening flags alone may be a lower
priority observation depending on demonstrated impact.

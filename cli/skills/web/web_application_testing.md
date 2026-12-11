---
name: web_application_testing
description: Structured testing of web application routes, sessions, authorization, and input handling
---

# Web Application Testing

Use this playbook for an assigned web application or route set. Keep testing
within the supplied hostnames, accounts, and actions.

## Map the Application

1. Establish a baseline with the landing page and normal navigation. Record
   redirects, cookies, security headers, and visible application behavior.
2. Discover routes from in-scope links, robots/sitemap files, application
   responses, and supplied documentation. Avoid broad wordlist scans until
   normal discovery is exhausted.
3. Identify user roles, state-changing actions, uploads, search/filter inputs,
   and routes that handle sensitive data.
4. Preserve representative requests and responses so later comparisons use
   the same method, headers, session, and body.

## Test High-Value Boundaries

- Compare unauthenticated, low-privilege, and authorized behavior when those
  accounts are provided. Check horizontal and vertical access separately.
- Change one object identifier or role boundary at a time. Use only assigned
  test data and confirm whether the server enforces ownership.
- Test input handling at the actual sink: query, template, command, file path,
  redirect, and browser-rendering contexts require different evidence.
- Review CSRF protections on state-changing actions and cookie/session flags.
- Check upload type, size, storage, retrieval, and processing paths without
  uploading harmful or oversized files.
- Use small, rate-limited discovery lists. Stop when responses indicate
  instability, rate limiting, or service degradation.

## Confirm and Report

A finding needs a reproducible request and a demonstrated security effect.
Record role, route, input, response difference, and impact. Report scanner
alerts or unusual pages as unconfirmed candidates unless reproduced.

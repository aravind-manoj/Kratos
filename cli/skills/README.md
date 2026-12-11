# Kratos Specialist Skills

Kratos loads Markdown playbooks into a specialist's system prompt when the
main agent creates it. Every specialist receives the baseline methodology and
exactly one task skill selected from the catalog. Create separate specialists
for separate jobs that require different playbooks.

Use qualified names such as `web/web_application_testing` or
`vulnerabilities/sql_injection_testing`. Skill files may use this frontmatter
format:

```markdown
---
name: example
description: Short catalog description
---

Skill instructions go here.
```

Jinja is used for the sub-agent prompt. Skill files are treated as literal
Markdown so examples and payloads are not altered while loading.

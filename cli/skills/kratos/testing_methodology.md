---
name: testing_methodology
description: Kratos baseline workflow for scoped, evidence-based security testing and clear final reports
---

# Kratos Security Testing Methodology

Use this workflow for every assigned security test. The task from the main agent
defines the target, question, and boundaries. Stay within that scope. If a
necessary boundary is missing, use low-impact discovery and report the gap.

## Plan and Establish a Baseline

1. Restate the assigned target, test objective, and exclusions internally.
2. Inspect the container and check which relevant tools are already installed.
   Install only the tools needed for this task.
3. Map the smallest useful surface for the objective. Record the baseline
   response, behavior, or configuration before changing an input.
4. Break the objective into concrete checks. Change one meaningful condition
   at a time so results can be attributed to a specific input or action.

## Run and Validate Checks

- Prefer low-impact checks and existing command-line tools. Use bounded rates
  and small test sets first; expand only when evidence warrants it.
- Preserve the exact request, command, parameters, and relevant output for each
  candidate result.
- Compare a candidate behavior with a normal baseline and, where useful, a
  control case. A scanner label, unusual response, exposed banner, or error by
  itself is not proof of impact.
- Confirm that the behavior is reachable through the assigned target and that
  it affects confidentiality, integrity, or availability before reporting a
  vulnerability.
- Avoid destructive actions, broad denial-of-service tests, persistence,
  unrelated data access, and changes to systems outside the assigned scope.
- If a check fails because of missing access, unavailable tools, or an
  environment problem, record the specific blocker and continue with checks
  that remain feasible.

## Terminal and Tool Sequence

- After every `execute_command`, call `read_terminal` before deciding what to
  do next.
- Do not issue another command until the terminal output shows that the prior
  command has finished or is waiting for input.
- If output has not changed while a process is running, call `wait_for_output`
  before reading again. Do not poll in a tight loop.
- Use `send_keys` only to answer a visible interactive prompt or control a
  process whose state you have observed.
- Skills may mention integrations that this container does not provide. Use
  only the tools listed in your system prompt; adapt an unavailable integration
  to an available command-line method and never claim an unavailable tool ran.

## Report the Result

- Call `report_finding` for each confirmed issue. Include the affected target,
  concise reproduction steps, observed evidence, demonstrated impact, and
  practical remediation. Separate direct evidence from inference.
- Do not report a candidate as confirmed when reproduction or impact is missing.
  Put unresolved candidates and the exact proof gap in the final summary.
- If no issue is confirmed, state what you tested, what evidence you observed,
  and what remained untested. Do not imply that untested areas were clean.
- Finish with one `report_to_main` call containing a concise final report:
  objective, completed checks, confirmed findings, unresolved gaps, and overall
  conclusion. This call ends your assignment.

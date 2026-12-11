# Mandatory gates (UX-001 §03–07, §15–16)

For each gate preserve a distinct evidence record with source IDs and artifact paths relative to the manifest. Expected results come from authoritative requirements or approved target contracts, not from the implementation under test. Reopen the earliest affected gate and all downstream gates when inputs change. The validator checks declared evidence, not its truth. Use the v3.2 hardened pipeline as the combined technical acceptance check; prior technical gates must pass before preparing the next gate's external evidence run. The skill does not execute project commands.

| Gate | Read | Required record | Pass condition |
|---|---|---|---|
| G0 Product discovery | CORE, PF-01–03, GOV-01 | scope, source inventory, product profile, tasks and measurable outcomes | Critical uncertainties resolved; sources/version and actual target identified |
| G1 Existing workflow | PF-04 | AS-IS and dependency/permission map, observed defects | Source-backed behavior, or explicit justified greenfield absence |
| G2 Target workflow | PF-05–14 | TO-BE, delta, decision log and transition contract | approved rules, justified automation, negative paths and verified guards; separate new features |
| G3 Interaction | PF-15–18 | screen/action inventory and friction comparison | every visible action necessary, real and linked; accessible alternatives |
| G4 Visual | VIS, UI, PLAT and relevant A11Y | design tokens, state matrix, platform profile | layouts and components serve approved tasks; applicable states and access considered |
| G5 Build | PF-19–21, FLOW, RES, DATA, DOC | working prototype/application or audit observations; test run artifacts | actual conditions, recovery, no premature success; simulation isolated |
| G6 Verify | PF-22–27, A11Y, QG, GOV-02–03 | evidence matrix, negative tests, review and decision | no critical finding or missing applicable mandatory evidence; real system evidence required for release |

For audit-only or concept work, document what is unavailable; do not turn missing implementation evidence into PASS. Use BLOCKED and distinguish a useful audit/draft from approved delivery. G0–G6 remain recorded. A distinct reviewer is preferred, not mandatory when unavailable; disclose same-agent limitation. For release, human authorization and real environment verification are separate from skill execution.

## Open findings and gate acceptance

Every OPEN finding needs a unique id, description and explicit blocking_gate (G0–G6). Missing or invalid gate classification blocks every acceptance check; do not default to G6. Assign the earliest gate whose acceptance criteria the defect violates, not the stage where it was discovered. Critical safety/security/data integrity blockers must be marked severity=critical and blocking_gate=G0; a declared critical finding blocks immediately even if assigned a later gate. Do not misclassify a blocker to defer acceptance. Every open finding is displayed even when its gate is later than the current check. G6 rejects all open findings. CLOSED findings require actual revision-bound evidence. Severity is otherwise optional for legacy compatibility; the validator cannot infer the real impact from prose. Do not close or bulk-assign legacy findings without review.

Example: `{"id":"B-01","status":"OPEN","description":"Light test result does not affect decision","blocking_gate":"G0"}`. A future-gate finding remains open and visible; a passing earlier check is not a release approval.

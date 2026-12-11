# Evidence workbook (copy into the project)

Use source-linked records, not empty checkboxes. Choose proportional detail but keep IDs stable. Do not commit sensitive logs or biometric data. Evidence files referenced by manifest must be local to its folder; use sanitized exports. The manifest is a summary/index, not a substitute for the following records.

## G0 scope, sources and product profile
Scope/mode/revision; objective; actors; platform/versions; owner; tokens; authorization; locales; data classification; measurable task and performance targets; devices/AT; document formats; uncertainties. Sources: `source ID | type | path:line/section | revision/date | scope | reliability | access limitation`.
Tasks: `task ID | role | trigger | goal | precondition | input | expected real result | postcondition | metric | source ID`.

## G1–G2 workflow and differences
AS-IS/TO-BE: `task ID | step | actor (system/user) | trigger | dependency | permission | write/side effect | result | source ID`.
Delta: `ID | current | target | existing/fix/new | rationale | source/approval | impact | open uncertainty`.
Friction: `task | mandatory actions before/after | repeated entry | waits | recovery | time target | justified decisions`.
Transitions: `transition ID | source state | event | guard | validation | target state | data effects | error/cancel/retry | source ID | test IDs`.

## G3–G4 screens/actions/states
`screen ID | task/transition | user need | entry/exit | necessary information | primary/secondary action | platform | states`.
`action ID | screen | availability guard | event/transition | data effect | feedback | focus outcome | accessible alternative | test ID`.
`component/screen | default | hover | pressed | focus | selected | disabled | read-only | loading | progress | empty | no results | error | success | offline | stale | partial | conflict | unauthorized | expired | N/A justification`.
Tokens and responsive profiles: values, source, contrast, density, theme, native units, supported sizes.

## G5–G6 evidence and review
`rule/task/transition ID | screen | platform/revision | source | test ID | scenario/data | expected | actual | PASS/FAIL/BLOCKED/N/A | artifact | responsible`.
Run normal, guard bypass, late/duplicate event, cancel declined/confirmed, retry, back, permission denial, disconnect, conflict and relevant usability/accessibility/device/render tests. Test expected data effects, not clicks alone. Track all applicable WCAG A/AA criteria separately.
`finding ID | severity | source | expected/actual | affected IDs | remedy | status | retest evidence`.
Review: business, transitions, usability, accessibility, reliability; reviewer and independence limits. Record gate status and final decision (draft/pending/blocked/accepted for stated scope); real release approval is separate. Exception record: rule, scope, reason, risk, alternative, approver, expiry, review; never override external or critical obligations.

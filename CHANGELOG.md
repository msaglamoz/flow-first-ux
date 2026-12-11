# Changelog

## 3.2.2 — fail-closed finding classification

- Require explicit G0–G6 blocking_gate on all open findings; unclassified findings block all acceptance checks.
- Show future-gate open findings in both CLI validators; declared critical findings block immediately and require G0. Reject duplicate finding IDs and invalid declared severity.
- Preserve closed-finding evidence requirements and add gate-boundary and pipeline regression tests.
- Review and classify legacy open findings before acceptance; no automatic G6 migration. UX-001 standard remains 3.1.0.

## 3.2.1 — security remediation

- Remove plan-controlled process execution identified by Socket in an older revision; no inherited test-process environment.
- Reject executable plan fields and legacy command cases. Separate begin, external project testing, collect and check; validate report provenance and source/plan identity.
- Retain fixed read-only Git snapshot queries and maintainer-only self-tests. Rebuild previous plans and receipts. External scan and agent effectiveness are not certified by package CI.

## 3.2.0 — evaluation candidate

- Source snapshot and assertion-file checks; fresh JUnit/TRX/axe/Lighthouse report validation.
- Reviewed inventory, flow graph, state coverage and complete web criterion accounting.
- Previous technical gate checks, explicit retry supersession, active report-to-manifest links.
- Expanded negative regression suite, actual pytest report integration, pinned skill-discovery and installation CLI smoke, pending-plan scaffolding, Windows CI and release governance documentation.
- Normative UX-001 remains v3.1.0. Existing evidence plans need regeneration. External agent, device and user evaluations are still pending.

## 3.1.1
- Stronger gate-validator regression tests; distinguish standard and skill versions.

## 3.1.0
- Risk classification, human approval, privacy, executable test contract and evaluation candidate.

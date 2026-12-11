# Flow First UX

![Flow First UX by ThinkPoint](assets/brand/social-preview.svg)

**An open Agent Skill by ThinkPoint.**

`UX-001 v3.1.0` · Skill `3.2.2` · MIT License · Evaluation release

Correct workflows before beautiful interfaces. A portable Agent Skill for product discovery, workflow engineering, interaction design, accessibility and evidence-based acceptance.

**Release status:** public evaluation candidate. External agent evaluations are pending. This is not an ISO certification or WCAG conformity certificate.

[Türkçe README](README.tr.md)

## Install

Extract the ZIP and copy the entire `flow-first-ux` directory into the appropriate skills folder. Do not rename it or move `SKILL.md` out of the directory. Python 3.12+ is recommended (3.9 compatibility is retained, but 3.9 is end-of-life). Git and Python are required for the mandatory hardened test pipeline; the package uses the Python standard library.

| Host | Project folder | Personal folder | Invoke |
|---|---|---|---|
| Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` | `/flow-first-ux` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | `/flow-first-ux` |
| Codex | `.agents/skills/` | `~/.agents/skills/` | `$flow-first-ux` |

Start a new session after installation if necessary. Ask the agent to apply the skill to a scoped task. Verify that the skill is discovered and that evidence is recorded. For hosted Claude or ChatGPT, consult the host's skill/plugin packaging and upload requirements; this archive is a standalone skill, not a marketplace plugin.

Install from the public repository (the current Skills CLI requires Node.js 22.20 or newer; check Node first):

**macOS / Linux:**

```sh
npx skills add msaglamoz/flow-first-ux
```

**Windows PowerShell:**

```powershell
npx.cmd skills add msaglamoz/flow-first-ux
```

For a global installation on Windows:

```powershell
npx.cmd skills add msaglamoz/flow-first-ux -g
```

If PowerShell blocks `npx.ps1` because it is not digitally signed, use `npx.cmd` as shown above. This uses the Windows command launcher and does not require changing PowerShell execution policy. To list globally installed skills, run `npx.cmd skills list -g`.

Platform discovery and installation must still be verified on the target host.

## Local verification

From the skill directory:

```sh
python scripts/validate_skill.py
python scripts/test_validator.py
python scripts/test_pipeline_selftest.py
```

From a project, initialize a manifest (replace the skill path with its installed location):

```sh
python path/to/flow-first-ux/scripts/init_manifest.py ux-evidence/manifest.json --mode prototype
python path/to/flow-first-ux/scripts/validate_gates.py ux-evidence/manifest.json --through G0
```

A new manifest intentionally fails until evidence is entered. Use `assets/workbook.md` for gate records. Use `scripts/hash_evidence.py` to calculate a file's SHA-256 digest. Only actual observations and executed tests may be accepted as evidence. A passing structural validator does not prove that claims are true.

For CI, run the hardened pipeline plus the gate validator through G6 on the exact source snapshot; require this check and independent review in branch protection. Do not commit personal data or confidential evidence. This repository includes a GitHub Actions workflow for its own package tests. It does not automatically configure downstream projects or enforce branch protection. Protect the validator and review rules from unauthorized modifications.

## Contents

- `SKILL.md`: concise instructions and triggering metadata.
- `references/`: Turkish normative source, English operational companion, gate contract and 91-rule index.
- `assets/`: evidence workbook and manifest template.
- `scripts/`: local format check, manifest initialization, hashing, gate validator and regression tests.
- `evals/`: 15 comparative evaluation scenarios; external agent runs pending.

## About ThinkPoint

Flow First UX is a ThinkPoint open engineering initiative: correct workflows, evidence-driven implementation and accessible interfaces for AI-assisted software development. The product name is Flow First UX; the portable skill identifier remains `flow-first-ux`.

- [Repository](https://github.com/msaglamoz/flow-first-ux)
- [Brand and attribution](BRAND.md)
- [Report an issue](https://github.com/msaglamoz/flow-first-ux/issues)
- [Package CI](https://github.com/msaglamoz/flow-first-ux/actions)

## Sources and boundaries

- https://agentskills.io/specification
- https://antigravity.google/docs/skills/
- https://code.claude.com/docs/en/skills
- https://learn.chatgpt.com/docs/build-skills

The skill applies UX-001's own engineering rules. Third-party standards and guidance are referenced, not licensed or certified by this package. The original skill and its documentation are released under the MIT License (see LICENSE in the repository). Third-party standards remain subject to their respective terms.

## v3.1 execution overlay
91 rules, risk classification, privacy and human gate approval. See `references/test-execution.md` for the mandatory executable coverage plan and `scripts/test_pipeline.py plan/begin/collect/check`. Project tests run in an authorized project-owned workflow; the skill only validates reports. Manual/device/user tests and authenticated human approval remain external. The structural validator and execution checker are both required, neither certifies semantic correctness.

## v3.2 hardened execution

[Execution guide](references/hardened-execution.md) · [Platform adapters](references/platform-adapters.md) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md)

The report validator needs a reviewed inventory baseline, flow model, current Git source fingerprint and real structured test reports. A previous manifest without those fields must be rebuilt; it is not silently migrated to PASS. The normative UX-001 standard remains 3.1.0. Run the package self-tests and inspect [CI](https://github.com/msaglamoz/flow-first-ux/actions). External agent/device/user evaluations remain pending; no certification or semantic guarantee is claimed.

For source-bound plan scaffolding see the execution guide. CI also exercises an actual pytest integration and a pinned skills CLI discovery and project-directory installation check; successful copying is not external-agent invocation.

## Security update 3.2.1

Removes plan-controlled command execution identified in the Socket review of an older revision. Plans now use `method: report`, with a producer and external execution metadata. The skill prepares destinations and validates reports without launching project tools. See [external evidence contract](references/hardened-execution.md). Rebuild legacy plans/receipts; no security-scan pass is claimed until independently confirmed.

## Finding acceptance fix 3.2.2

Every OPEN finding needs a unique id, description and explicit blocking_gate (G0–G6). Missing or invalid gate classification blocks every acceptance check; do not default to G6. Assign the earliest gate whose acceptance criteria the defect violates, not the stage where it was discovered. Critical safety/security/data integrity blockers must be marked severity=critical and blocking_gate=G0; a declared critical finding blocks immediately even if assigned a later gate. Do not misclassify a blocker to defer acceptance. Every open finding is displayed even when its gate is later than the current check. G6 rejects all open findings. CLOSED findings require actual revision-bound evidence. Severity is otherwise optional for legacy compatibility; the validator cannot infer the real impact from prose. Do not close or bulk-assign legacy findings without review.

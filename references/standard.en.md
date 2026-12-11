# UX-001 v3.1 — English operational companion

The original Turkish reference contains the full source text, tables, examples, and external references. This companion retains every named rule; read corresponding original sections for precise wording. The standard is independent of brand, industry and framework. Mandatory applicable rules are required; recommendations are adaptable and N/A requires justification. This is an internal engineering contract, not third-party certification.

## Core and Flow First (§02–07)
- CORE-01: Resolve conflicts in this order: legal, accessibility, security, correctness; task success, no data loss and control; native platform; component/theme consistency; appearance. Resolve conflicts jointly, not by waiving external obligations.
- PF-01: Record all seven gates as PASS/FAIL/BLOCKED; reopen dependent gates on change; unresolved critical uncertainty permits only draft.
- PF-02: Record source type, location, revision/date, scope, reliability and unavailable sources.
- PF-03: Task ID, role, trigger, goal, preconditions, input, actual expected result, postcondition and success measure.
- PF-04: AS-IS user and automated steps, dependencies, permissions, writes, side effects, alternatives and defects.
- PF-05: TO-BE step purpose/outcome and differences; distinguish existing, proposed fix and new feature.
- PF-06: Resolve source/behavior conflicts with authoritative owner or valid tests. Do not treat assumptions as facts.
- PF-07: Compare mandatory actions, repeated entry, waits, errors/recovery and duration; preserve permission, security and informed choice.
- PF-08: Unique transition ID, from state, user/system trigger, guard, validation, target, side effects, error/cancel/retry path, source and test IDs.
- PF-09: Auto-advance on verified system results; ask only for meaningful choices/consent/correction. A timer is not proof.
- PF-10: Show success only after trusted result and postconditions; no direct URL, menu, back or test bypass.
- PF-11: Distinguish cancel request and committed cancellation. Declined cancellation preserves progress; late events cannot mutate another session; preserve context.
- PF-12: Identify error origin, recoverability and retry entry; permission denial returns to originating task; reuse valid completed work unless security requires retry.
- PF-13: Deterministic timeout, duplicate/late events, backgrounding, offline, concurrent changes and cleanup.
- PF-14: No unreachable states, dead ends, contradictory flags, stale success or unauthorized bypass; safe terminal exit.
- PF-15: Screen ID, task/transition, need, entry/exit, necessary information, primary/secondary actions, platform and states.
- PF-16: Each visible action has tested behavior, availability, data effect, feedback and focus outcome.
- PF-17: No redundant technical screens, confirmations, selections, repeated input, modals or navigation; show meaningful progress.
- PF-18: Visible automation result, stop/undo/correction as appropriate, accessible alternatives and genuine permissions.
- PF-19: Distinguish live, mock and proposed. Label sample data; no false claims of device/service operations or verification.
- PF-20: Simulation controls outside user UI; test tools follow guards, not direct success shortcuts.
- PF-21: Normal, empty, loading, fail, cancel, recover paths clickable or justified out of scope; separate mockup/prototype/real implementation.
- PF-22: Bidirectional source → task → rule → transition → screen/action → test → evidence; inspect orphan requirements/actions.
- PF-23: Negative tests for missing guard, direct success, late/duplicate event, cancel/back/retry/interruption; assert data and side effects, not clicks only.
- PF-24: Separate business, transition, usability, accessibility and reliability review. Prefer different reviewer; disclose same-agent review limit.
- PF-25: Test ID, revision, environment, data, expected/actual outcome, status and evidence file. Never claim unrun tests.
- PF-26: Unverified flow, wrong postcondition, bypassable guard, data loss, security or inaccessible core task block acceptance; missing evidence is pending.
- PF-27: Retest dependent screens/platforms/tests after changes and close reviewer findings before passing.

## Visual and components (§08–09)
- VIS-01: Central semantic tokens for colors, sizes, type, icons, shadow, motion. Avoid hardcoded duplicate styles.
- VIS-02: Clear task hierarchy; reduce nested cards, repeated headings, ornament.
- VIS-03: Test scaling, line height, long labels, narrow layouts, dark/high contrast.
- VIS-04: Right-align comparable numbers, tabular figures where possible, monospace codes when useful.
- VIS-05: Text/icon/mark plus programmatic states; never color alone; measure adjacent-color contrast.
- UI-01: Clear active context/account, authorized navigation, safe exit; verified connection and counts.
- UI-02: One task heading; real breadcrumbs only; safe context/filter/tab preservation.
- UI-03: Summary/worklist/detail links preserve relevant filter/record/reason; recheck authorization.
- UI-04: Labeled integrated searchable selector when needed, keyboard, clear, counts, no-results; search preserves and discloses hidden selection.
- UI-05: Semantic table headings/sort, pinned ID where needed, accessible pagination/virtualization; native radio/checkbox equivalents.
- UI-06: Current/completed stages and back conditions; live summary/next action.
- UI-07: One dominant primary action per group, clear secondary, native order; accessible icon names.
- UI-08: Explain disabled state and recovery accessibly, not hover-only.
- UI-09: Meaningful safe modal focus, contained navigation, restored focus; safe Escape/back and contextual Enter.
- UI-10: Context help, discoverable shortcuts/command search when needed, no assistive technology collisions.

Suggested, not mandatory brand defaults: primary #0054C7, text #14213D, surface #FFFFFF, canvas #F5F7FA, muted #475569, border #64748B, selected #E3EEFF, focus #0054C7, success #16733B, danger #B42318, warning #8A4B08. Spacing 4/8/12/16/24/32/48; radius 6–8 native units; web body 16, supporting 14, section 20–24, title 28–32 CSS px. Use project tokens and measured contrast; support density and reduced motion. Selection screen pattern: shell, task/context, steps if needed, search/filter, list, summary, secondary/primary actions.

## Forms, resilience and platform (§10–12)
- FLOW-01: Persistent labels, format/example, optional placeholder; real required rule, no wrong default, contextual fields with data effects disclosed.
- FLOW-02: Inline errors, summary if needed, meaningful error focus; preserve inputs; server validates authority and rules.
- FLOW-03: Dirty state including nested records; save/discard/continue on navigation, refresh, close or account change; safe drafts without sensitive data.
- FLOW-04: For irreversible/financial/legal actions show scope and effect; preview/correction/confirmation/undo as appropriate.
- FLOW-05: Prevent duplicate submit; server idempotency/equivalent; query ambiguous outcome.
- FLOW-06: Bulk scope/count/effects and page vs all; distinguish partial success; retry eligible failures only.
- FLOW-07: Version conflict without silent overwrite; show current and edits, safe merge/reload.
- FLOW-08: Noninterrupting success; auto-next only in expected serial mode with context.
- FLOW-09: Explain locked/unauthorized/expired record and next step; not UI-only enforcement.
- RES-01: Suggested budgets: ~100 ms feedback, >1s visible wait, >10s progress and safe cancel if possible; measure and tailor.
- RES-02: Background refresh preserves edits/focus; test timeout, reconnect, malformed response, app restart; offline queue/sync/conflict if supported, else safe block and draft.
- RES-03: Human problem + action, no technical exceptions or secrets, optional nonpersonal support ID.
- PLAT-01: Adaptive navigation and content, essential information/actions retained, justified scrolling for 2D data; fixed controls never obscure focus/keyboard/content.
- PLAT-02: Profile supported OS/browser, minimum logical window, devices/assistive tech, density, performance and data; distinguish physical vs logical pixels.

State matrix: default/hover/pressed; focus/selected; disabled/read-only; loading/progress; empty/no results; error/success; offline/stale; partial/conflict; unauthorized/expired. Justify nonapplicable states. Web: 320 CSS px reflow and 200% text, semantic controls, keyboard/browser back; suggested 44×44 CSS px, verify WCAG 2.5.8 separately. Desktop: native window/keyboard/focus; suggested dense rows 36 logical units, test 100/125/150/200% DPI. iOS/iPadOS: HIG, safe area, Dynamic Type, VoiceOver, native navigation, suggested 44×44 pt. Android: Material, system back, TalkBack, font scaling, orientation/window classes, suggested 48×48 dp. Terminal: distance/light, large targets, alternative input, safe session reset and timeout. PDF/Excel: purpose-specific layouts, semantics and edge-data output tests. Do not equate px/pt/dp.

## Accessibility (§13)
- A11Y-01: WCAG 1.1.1 alternatives; 1.3.1 relationships; 1.4.1 color; 1.4.3 normal text 4.5:1, large 3:1; 1.4.11 necessary nontext 3:1 (exceptions apply).
- A11Y-02: 1.4.4 200% text; 1.4.10 reflow at 320 CSS px equivalent (2D exception); 1.4.12 text spacing no loss.
- A11Y-03: 2.1.1 keyboard, 2.1.2 no trap, 2.4.3 order, 2.4.7 visible, 2.4.11 focus not entirely hidden; modal/tooltip tests.
- A11Y-04: 2.5.8 24×24 CSS px or criterion exceptions; 2.5.7 single-pointer alternative to dragging unless exception; 2.5.3 visible label in accessible name.
- A11Y-05: 3.3.1 error, 3.3.2 labels, 3.3.3 suggestions, 3.3.4 relevant critical transaction prevention, 3.3.7 repeated entry, 3.3.8 accessible authentication; allow paste/password manager.
- A11Y-06: 4.1.2 name/role/value, 4.1.3 status messages; test dynamic changes/reading order and selected states with screen reader.
- A11Y-07: Evaluate every applicable A/AA criterion in official checklist, including media, timing, flashing, language, consistent help/navigation; document full pages and processes. Automation alone inadequate. Web WCAG 2.2; nonweb adapt WCAG2ICT (informative), native requirements. Test keyboard, screen readers (NVDA, VoiceOver, TalkBack), zoom, contrast, reduced motion, touch.

## Data and documents (§14)
- DATA-01: Plain user language, problem + action; localization, long text, plurals, RTL if needed.
- DATA-02: Locale/date/time zone/currency/decimal/units, explicit format, business precision and rounding.
- DATA-03: Copyable IDs when useful, mask sensitive by default, authorized reveal/copy, no secrets in logs.
- DATA-04: Graph/map title, unit, period, source/freshness/filter; noncolor meaning, accessible summary/table and map alternative.
- DATA-05: Permission/session/reauth clear; server authorization; safe cleanup on account/device change.
- DOC-01: PDF selectable text, logical reading order, headings/table, page number/language, tagged PDF/alt if applicable; edge data and page breaks render.
- DOC-02: Excel headers, real numeric/date cells, units/filters, meaningful sheet names, avoid merged clutter, large data/locale/formula and export security.
- DOC-03: Same authorized data, filter and calculations across UI/PDF/Excel/print; verify dates/scope/totals and restrict sensitive export. Test semantic accessibility as well as render; separate PDF/UA target when needed.

## Quality and governance (§15–17)
- QG-01: End-to-end tasks, invalid input, back, authorization, rules; verify actual outcomes.
- QG-02: Dirty forms, duplicate submit, disconnect, conflict and partial success; no silent loss/duplication.
- QG-03: States, keyboard, label, selection, disabled reason, context and warning-to-record tests.
- QG-04: Applicable accessibility criteria with automatic + manual, screen reader/real device; criterion evidence.
- QG-05: Supported sizes/DPI/themes/long labels/large numbers/empty/error/loading; visual regression and human inspection, document pages individually.
- QG-06: Measure duration, latency percentiles, error/timeout against profile budget.
- QG-07: Representative users, task success/time/errors/help/perceived ease; predefine sample/targets.
- QG-08: Regression adjacent flows/platforms/permissions/outputs, open issues/change log.
- GOV-01: Product profile: owner, platform, tokens, roles, tasks/rules, terminology, locale, budgets, usability targets, device/AT matrix, document formats, data classes.
- GOV-02: Version standard and catalog component anatomy/state/accessibility/examples/tests; exception ID/scope/reason/risk/alternative/approver/expiry/review. No exception overrides external requirement or critical blocker.
- GOV-03: Apply UX-001 + profile, sequential gates, AS-IS and verified target, inventory before visuals; preserve shared components, distinguish assumptions/features, reopen on change. Trace tests to independent expected results; report gaps and never declare unverified release.

External references: ISO 9241-110:2020 https://www.iso.org/standard/75258.html (full licensed text not reviewed); Nielsen https://www.nngroup.com/articles/ten-usability-heuristics/; SAP https://www.sap.com/design-system/; Fluent https://fluent2.microsoft.design/; HIG https://developer.apple.com/design/human-interface-guidelines/; WCAG https://www.w3.org/TR/WCAG22/ and https://www.w3.org/WAI/WCAG22/quickref/; Android https://developer.android.com/guide/topics/ui/accessibility/apps; Material https://m3.material.io/; WCAG2ICT https://www.w3.org/TR/wcag2ict-22/. Verify current official sources when auditing. These design decisions are not literal third-party requirements.

## v3.1 additions (normative Turkish source §§03, 14, 16, 18)
- PF-28: Assign the highest applicable risk: low (copy/visual/layout only; no flow/data/permission/business change), medium (new screen/transition or form/validation/error change), high (identity, authorization, payment, legal consequence, personal/biometric data, irreversible action or new product). If uncertain, use the higher tier. Record rationale; low uses Annex A, medium adds affected transitions and evidence (B/C), high uses the full §07 record and a new independent review. No gate may be skipped.
- PF-29: G0–G2: product owner and business-rule authority; G3–G4: design owner, additionally product owner for high risk; G5–G6: test owner, additionally security and data protection owner for high risk. Map roles to humans in the product profile. High risk requires an approver distinct from the preparer. AI agents cannot approve gates. Technical verification is distinct from human approval.
- PRIV-01: Before collection explain data, purpose, retention, controller and sharing; record lawful basis confirmed by authorized person.
- PRIV-02: If consent is the basis, obtain separate unselected revocable consent; explain refusal and alternatives. Do not assume consent is the only basis.
- PRIV-03: Minimize collection/display/storage; mask sensitive fields.
- PRIV-04: Define retention, deletion, encryption and access for biometric/document images; exclude them from logs/analytics/errors; use synthetic or authorized test data.
- PRIV-05: Provide accessible alternatives to camera, biometrics or body movement; otherwise document rationale and approved risk.
- PRIV-06: Show only checks actually performed; never claim an unperformed verification passed.
Exploratory drafts may be produced at any stage if visibly labeled; they are never approved or implementation evidence (PF-01, GOV-03). Dark theme token examples and Annexes A–C are in the original.

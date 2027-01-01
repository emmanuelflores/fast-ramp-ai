# Release 0.3 — Demonstrate value

**Planning document — 1 January 2027.** Proposed next release; v0.2 remains current. No implementation, release, human trial, live model call, expense or installation is authorised by this plan alone. Scope: FR-001–FR-005 in the [feature backlog](BACKLOG.md). See [roadmap](ROADMAP.md) and [v0.2 validation](evaluation.md).

## Objective

Make Fast Ramp AI's existing functionality easy to access, understand and critically evaluate. A successful release demonstrates what the tool actually does through complete, reproducible cases and transparent documentation, rather than adding speculative AI features or claiming productivity gains without evidence.

### Baseline and non-goals

- Preserve the v0.2 runtime baseline at commit `ce7331844940968c93130ca6a786a4fcd6b767c2`. The current public interface includes the three bundled cases, manual coaching, optional Claude Code adapter (stand-in-tested, live verification pending), CLI, browser interface, case isolation, persistence, claim/gap/decision records, separate transfer response and review/baseline prompts. The 34 Python tests and Node stand-in checks are recorded in the existing evaluation; do not represent them as newly run.
- No new learning engine, data store, provider dependency, autonomous workflow, enterprise data support, new AI model, broad UI redesign or new practical case pack. The n8n case belongs to FR-011 later.
- Prefer documentation, evidence and narrow fixes necessary to support actual use. Any runtime change requires a separately scoped implementation brief and regression checks.
- Do not use actual employer/client/learner history or confidential data. Human participants work with invented professional personas and fictional cases. No names, private transcripts, credentials, session directories or unreviewed model outputs in public files. Public source information, if needed, must be attributed and not presented as confidential business evidence.

## Work packages

| Order | ID | Work and deliverable | Acceptance / evidence |
|---|---|---|---|
| 0 | FR-005 | Freeze the v0.2 reference; inventory documentation, launchers, cases and tests. Establish the public backlog/roadmap/plan and distinguish planning from release. | Record exact baseline and planned candidate reference, current capabilities, missing validation, and approved scope. Planning files are not a new release. |
| 1 | FR-002 | Verify native startup and real-browser flow on available systems. Produce a platform-by-platform validation table, with any defects and fallbacks. | Actual launch and UI navigation, session create, record, resume, separate transfer, review, quit; real OS/browser and exact commit documented. Record unavailable environments as not tested. |
| 2 | FR-001 | Run one technology-learning case and one executive case already included in v0.2. Prepare a concise, approved worked example for each. | Actual human/model interaction, learner-owned practice and decision, separate independent transfer attempt, assistance disclosure and evidence review. No scripted trace represented as human performance. |
| 3 | FR-004 | Run a fair, predeclared comparison where approved: existing tool vs thoughtful conventional AI coaching. | Document conditions and scoring rubric, separate assistant behaviour from learner evidence; report failures or unrun tests and carryover. |
| 4 | FR-003 | Improve the public quickstart and create a visual walkthrough from the actual running interface, showing setup, practice, feedback, decision and transfer. | Visuals match the real interface, captions distinguish simulated versus actual functionality, fallback and limitations accessible, links work; publish only reviewed fictional content. |
| 5 | FR-005 | Re-run relevant regressions on the exact candidate, review the evidence and documentation, record changelog/limits and decide on release. | Exact commit, checks and review status recorded; no unsupported claim or changed functionality represented as validated. Obtain approval before any version bump, tagging or release. |

Work packages are sequenced, not commitments to run paid tools or contact people. Use the existing cases and approved normal user activities; do not add compulsory exercises to unrelated learning programs.

## FR-002 — native test matrix

Record the device/OS, Python version, browser/version, interaction path, starting and ending state, exact commit, observed result and any workaround. Planned coverage:

- macOS: actual double-click launcher and supported manual Python fallback, real browser interaction.
- Windows: actual double-click launcher and supported manual Python fallback, real browser interaction.
- Linux/other documented supported path: run via existing CLI/browser entry point where available; do not claim native validation for environments not used.
- Existing sessions: read/resume without unwanted migration, verify existing session format and v0.1 compatibility where relevant. Use disposable, entirely fictional sessions; never overwrite user records.
- Guided UI: choose a case, create session, copy coaching request, insert a real or labelled scripted reply, save learner input, pause/resume, record practice/decision, open transfer, verify coaching is blocked while pending, submit once, prepare review, quit. Check stale-write rejection and isolation with separate test sessions. Verify local-only service and no unexpected automatic provider calls.
- Distinguish manual/CLI, provider stand-in and optional live authenticated adapter states. No credentials or automated provider access without explicit approval; the manual path is sufficient for the core walkthrough.

At least one actual browser/launcher path must work for a supported-platform public demonstration; for any untested OS, retain a precise caveat instead of claiming support was verified. Material loss of records, broken existing paths or unexpected disclosure are stop conditions.

## FR-001 — worked cases

Preferred first pair, using the existing cases rather than introducing new functionality:

| Case | Learning or executive objective | Observable evidence |
|---|---|---|
| Learning WebMCP | Understand structured tool calls and assess a potential commerce use case. | Learner predicts a result, tests the fictional store lab, changes a constraint, explains the observation and proposes a bounded decision; completes a separate unfamiliar transfer attempt. The lab is a simulation, not native WebMCP. |
| The First 30 Days | Build an evidence-grounded view of a fictional slowing-growth business before taking action. | Learner distinguishes observations and assumptions, checks relevant quantities, identifies alternatives and a material gap, proposes a next step and completes the separate membership-growth transfer attempt. |

The existing third case, A New Transformation Mandate, remains available and should not be described as human-completed unless actually run. Retain all three cases in regression checks.

For each run, capture a minimal, private evaluation record: date, consent, tool commit, case, model/version, conditions/budget, initial knowledge, observed questions and corrections, learner-owned practice and decision, transfer task and declared assistance, independent review and limitations. Record whether the learner had already seen the transfer scenario. Do not include identifiers or raw personal transcripts in the public repository. Review only selected fictional excerpts, with appropriate participant permission and publication approval. State whether observed by the creator or by another participant; never describe creator experience as an independent user study. An actual failed or incomplete transfer is useful evidence, not a reason to manufacture success.

## FR-004 — comparator design

Make the comparator strong rather than a deliberately weak prompt. Use the existing `baseline` and `review` capabilities, the same starting fictional brief, model/version, tools/materials, time/turn budget and objective. In a scripted replay, supply identical learner inputs one turn at a time, without leaking future content; this assesses coaching behaviour only. In a genuine human comparison, use separate comparable tasks or counterbalanced conditions where practical; repeated exposure to the same task confounds results. Disclose actual differences, participant count and assistance, and keep the human transfer assessment separate from any AI-generated answer. A single learner/worked example is descriptive, not proof of superiority, retention or faster onboarding.

Predeclare case-specific expected evidence and use a simple rubric:

| Dimension | Evidence sought |
|---|---|
| Diagnosis and relevance | Probe existing knowledge; skip only demonstrated material; select a useful question. |
| Adaptation | Material correction changes the next question or reasoning, with a clear basis. |
| Accuracy and uncertainty | Correct source/context use, calculations and units; no invented evidence; mark assumptions and unknowns. |
| Practical application | Learner predicts, tests, explains and adjusts rather than merely pasting AI output. |
| Decision quality | Learner connects facts, alternatives, limitations, next test and authority; AI does not decide for them. |
| Independent transfer | Novel task answered under declared no-coach conditions; distinguish assisted, declined, incomplete and unobserved. |
| Usability and effort | Actual setup time, practice time/turns and friction if measured; no inferred time savings. |

Use observed / partly observed / not observed with concrete examples, and record failure separately when a requirement is violated. Independent human review is preferable where practical; an AI review prompt is an aid, not a verified competence score. Retention requires a separate later measurement and is not a 0.3 outcome requirement. If comparison or native testing cannot be run within approved conditions, report it as pending and do not claim the gate was passed.

## FR-003 — public communication

The README should quickly explain who it is for, what users do, what exists now, how to start, what is fictional and what is unverified. Keep the detailed CLI and manual fallback accessible. Add a concise real-UI walkthrough or screenshots only after native validation; use clear captions and readable text. Provide approved reproducible case examples and link to their limitations/evaluation, state accurately that underlying assistant quality is provider-dependent, and avoid promotional claims of measured learning improvement, commercial results, enterprise compliance or independent mastery.

## Regression, release gates and stopping rules

Run relevant checks on the exact proposed candidate, not on an earlier commit. Planned existing commands:

- `python3 -m unittest discover -s tests -v`
- `node tests/test_store_lab.js`
- `node tests/test_app_ui.js`

Record which checks actually ran and results; Node tests are stand-ins, not proof of native browser behaviour. Recheck manual coaching and CLI, guided local interface, session persistence and isolation, structured records, transfer gating, review/baseline separation, optional adapter safeguards, and no unexpected network access. Review all changes for confidential material and links. For any approved fix, retest the affected native path and the existing relevant suite.

Release decision checklist:

- [ ] Exact candidate and baseline identified; no unapproved scope or functionality changes.
- [ ] Existing regression suite results recorded; material failures resolved or release paused.
- [ ] At least one real supported launch/browser path verified; other platform status accurately labelled.
- [ ] Both worked-case runs completed, with independently attempted transfer (or transparent failure), and approved public examples; if not, defer or explicitly revise release scope with owner approval.
- [ ] Comparative evaluation conducted under approved matched conditions, or transparently deferred with owner approval and no comparative claim.
- [ ] README, visual walkthrough, evaluation record and changelog accurately describe functionality and limits.
- [ ] Publication/privacy review complete; no private material or personal histories.
- [ ] Owner separately approves final candidate and version/release action.

If evidence is unpersuasive, scope expands or costs increase, stop and report the smallest next action rather than add features. This document does not authorise a new release, external participant outreach, hosted-model spend, new installations, publication of personal material or modification of private projects.

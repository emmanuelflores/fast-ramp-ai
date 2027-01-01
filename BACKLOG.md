# Fast Ramp AI — feature backlog

Updated: 1 January 2027  
Current documented release: **v0.2**. All items below are planned unless explicitly marked otherwise. This backlog does not change the runtime or authorise implementation. See [roadmap](ROADMAP.md), [Release 0.3 plan](RELEASE-0.3-PLAN.md) and [existing evaluation](evaluation.md).

## Prioritisation and status

- P0: credibility, evidence and accessibility before new intelligence features.
- P1: targeted improvements to professional reasoning and learning, after evidence from relevant experiments.
- P2: expanded practical capabilities only where justified by use.
- "Planned" is not implemented, tested, demonstrated or released. Maintain these distinctions in future updates; never imply that tests of software establish learning or executive outcomes.
- Keep the existing IDs when refining scope. Check for overlap with the current v0.2 capabilities before starting; extend those capabilities rather than rebuilding them.
- Complexity is an initial qualitative estimate, not a delivery commitment.

## P0 — Credibility, evidence and accessibility

| ID | Feature | Priority | Complexity | Acceptance criteria | Status |
|---|---|---|---|---|---|
| FR-001 | Documented end-to-end learning and executive cases | Very high | Low | Complete an existing technology-learning case and an existing executive case with a consenting human participant, using fictional case material and actual model interaction. Record conditions, learner-authored reasoning, assistance, limitations and transfer result separately. Prepare approved, sanitised worked examples; report any unrun cases explicitly. | Planned |
| FR-002 | Native browser and installation validation | Very high | Low–medium | Exercise the real browser, launcher and save/resume workflow on the platforms actually available. Record OS, browser, version, exact commit and outcomes; verify isolation, transfer gating and clean quit. Mark unavailable platforms or failed checks honestly. Preserve the v0.2 manual/CLI fallback. | Planned |
| FR-003 | Visual product demonstration and public documentation | High | Low | Publish concise, representative screenshots or a short demonstration of the actual running interface using fictional data, with an accessible text explanation and real quickstart. Distinguish live UI from simulation; no unsupported outcome claims. | Planned |
| FR-004 | Comparative evaluation | Very high | Medium | Predefine a fair baseline with the same model/version, task, permitted resources and comparable time/turn budget. Compare observable coaching behaviour separately from independent human performance. Record conditions, assistance, missing runs and carryover; do not claim causal superiority from a small trial or scripted replay. | Planned |
| FR-005 | Public roadmap, changelog and validation status | High | Low | Maintain traceable backlog IDs, current release, planned versus validated status, dated changes, limits and links to evidence. This planning commit establishes the roadmap and backlog; release-specific changelog and evidence updates remain pending. | Planned (planning documentation established) |

## P1 — Core intelligence improvements

| ID | Feature | Priority | Complexity | Acceptance criteria | Status |
|---|---|---|---|---|---|
| FR-006 | Evidence accuracy and hallucination resistance | Very high | Medium | Use actual source passages for consequential claims; check units, periods and denominators; distinguish case-supported, reported, assumed and unknown claims; correct superseded conclusions without erasing their provenance. Test contradictory evidence, inaccessible sources and untrusted document instructions. Never invent a source or widen permissions. | Planned |
| FR-007 | Learning from interactions and feedback | Very high | Medium | Extend the existing correction-aware next-request behaviour. Adapt explanations and questions after ordinary feedback, retain only explicitly approved durable preferences, separate learner observations from AI output, support correction or retirement, and verify fresh-session recall without cross-case leakage. | Planned |
| FR-008 | Proactive questioning and adaptive discovery | Very high | Medium | Use the case evidence and prior learner inputs before asking one consequential question at a time; adapt follow-up to the answer; avoid repetition, premature recommendations or interrogation. Allow unknown, pause and skip; compare with the current coaching baseline. | Planned |
| FR-009 | Flexible learning modes | High | Medium | Support natural transitions between exploration, practical work, deeper understanding and validation. The learner retains control; no mandatory mode selection or continuous examination. Preserve explicit independence boundaries during transfer and do not mark assisted work as unaided. | Planned |
| FR-010 | Progressive strategic understanding | High | Medium | Extend existing decision records to connect objectives, mandate, economics, constraints and plausible alternatives. Update reasoning when material evidence changes; state unresolved uncertainty, readiness and the smallest next check. Test evidence-driven revisions without letting the assistant own the decision. | Planned |

## P2 — Expanded practical capabilities

| ID | Feature | Priority | Complexity | Acceptance criteria | Status |
|---|---|---|---|---|---|
| FR-011 | Practical technology-learning cases, starting with n8n | High | Medium | Develop a self-contained fictional business automation case only after learning evidence justifies it. Use verified public documentation, explicit learning objective, learner-owned practice, observable expected behaviour and a separate transfer problem. Distinguish a simulation from native platform execution; no required paid service or real client data. | Planned |
| FR-012 | User-defined learning and professional objectives | High | Medium–high | Allow a bounded user-defined fictional objective without creating an uncontrolled general-purpose data intake system. Derive relevant gaps and adaptable practice from it, maintain clear scope and isolated session records, and retain the existing three cases and paths. | Planned |
| FR-013 | Lightweight retention and knowledge-transfer tracking | Medium–high | Medium | Extend existing one-response transfer exercises with optional delayed recall and application evidence; distinguish shown, retained and applied. No automatic competence claims, forced quizzes or mandatory scheduling. Test recall and reset/record behaviour separately from educational outcomes. | Planned |
| FR-014 | Evidence-based professional capability profile | Medium–high | High | Only after relevant experiments establish value, allow a clearly scoped, learner-reviewed summary of demonstrated capabilities and gaps; separate self-report, assisted work and independent evidence, make corrections possible, avoid personality inference or unsupported scores, and do not merge personal histories across projects by default. | Planned; deferred until evidence supports it |
| FR-015 | Simplified optional AI-provider integration | Medium | Medium | Improve the existing optional provider adapter only where usability evidence warrants it. Validate actual supported provider behaviour separately from scripted stand-ins; clear data/retention notice, explicit opt-in, failure handling, no silent external calls, no credentials in records. Preserve manual provider-agnostic path and avoid new mandatory dependencies. | Planned |

## Reuse and publication boundaries

The project was informed by private professional learning and executive preparation experiments. Reuse their general principles and validated methods selectively, not entire systems. Improvements in evidence reliability, feedback, questioning, strategy, practical learning and retention are candidates, not claims that those capabilities already work in Fast Ramp AI.

Any transfer of code, prompts, examples or other materials requires an explicit review of ownership/licence, dependency, confidentiality, accuracy and relevance. Use a clean, generic implementation or sanitised examples. Never copy private profiles, workspaces, interview history, learning records, employer/client material, credentials, internal repository links or transcripts into this public project. Use fictional information only in demonstration sessions; public sources can support a fictional scenario when accurately attributed. Do not disclose private source materials.

Prioritise a small amount of evidence and usable functionality over feature count. Treat actual learner performance and comparative benefit as unproven until observed and appropriately evaluated.

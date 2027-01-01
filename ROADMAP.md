# Fast Ramp AI — public product roadmap

Updated: 1 January 2027  
Current documented release: **v0.2**, working local prototype for synthetic case practice. The roadmap below is planning only; future version labels are provisional and are not released versions.

## Product direction

Help experienced professionals get up to speed in unfamiliar roles, businesses and technologies by building on existing expertise through practical experience. AI should help people become better at their jobs, not simply faster at completing tasks.

Fast Ramp AI is a small public, runnable demonstration of selected approaches to professional learning and executive effectiveness. Its origins in professional learning and executive preparation inform the design, but the packaged application and its public cases must earn their own evidence. It is not a production enterprise platform or a validated certification system.

Keep the public tool focused on three applications:

1. Learning unfamiliar technologies.
2. Preparing for new roles, mandates or businesses.
3. Developing and challenging informed professional decisions.

The current synthetic cases, CLI and guided local interface, persistent case records, structured claims/gaps/decisions, transfer exercise and independent review/baseline prompts are the foundation. Do not duplicate those features.

## Proposed sequence

| Increment | Objective | Backlog scope | Release gate |
|---|---|---|---|
| **0.3 — Demonstrate value** | Make the existing tool accessible, credible and easy to understand. | FR-001–FR-005 | Actual case evidence, tested supported launch path(s), clear limitations, reproducible evaluation records and reviewed public materials. See [detailed plan](RELEASE-0.3-PLAN.md). |
| **0.4 — Intelligence and trust** | Improve evidence reliability, adaptation to feedback, natural discovery and strategic reasoning. | FR-006–FR-008, FR-010 | Reuse validated principles only; compare the candidate with the existing tool under matched conditions, fix material regressions and document residual limits. |
| **0.5 — Practical flexibility** | Enable flexible learning approaches, relevant technology cases and bounded new objectives. | FR-009, FR-011–FR-012 | Demonstrated user need, meaningful independent practical application, no unnecessary platform or data complexity; retain existing case usability. |
| **Future — Personal capability development and optional integration** | Investigate retention, evidence of individual capability and simpler optional provider access. | FR-013–FR-015 | Clear additional value, privacy and consent review, proportionate implementation and independent validation. |

Version numbers are tentative. No delivery dates, product outcomes, implementation approval or release commitments are implied. Review priorities against actual use; defer or retire features that do not add material value. The [feature backlog](BACKLOG.md) is the source of stable feature IDs, scope and acceptance criteria.

## From research to public functionality

1. Observe a genuine professional learning or decision-making problem.
2. Evaluate a candidate technique in its original context and identify what has and has not been demonstrated.
3. Decide whether it adds value to the current public case workflows, rather than adding features for novelty.
4. Adapt or independently implement only reviewed, non-sensitive and appropriately licensed material. Maintain the local, simple, provider-agnostic design by default.
5. Verify behaviour in a reproducible synthetic case, then seek actual human evidence where appropriate. Record failures and limitations.
6. Publish the selected improvement only after explicit review and approval, without private workspaces, records or private repository details.

### Candidate research themes

- Executive preparation: consequential claim accuracy; source-grounded correction; adaptive discovery; feedback; strategic reasoning.
- Professional learning: relevance-led practice; flexible tutoring; independent understanding; delayed recall and transfer.
- Both: permission-bounded, persistent context; learner-owned decisions; transparent distinctions between assisted versus unaided work and observed versus assumed results.

These themes are not a claim of already validated learning or business outcomes.

## Guardrails

Keep the current CLI/manual workflow and local browser interface usable; no automatic network call, new mandatory paid service, external account configuration or sensitive-data feature. Avoid a full LMS, proprietary model, complex multi-agent infrastructure or enterprise connectors until evidence supports the need and a separate design is approved. Do not expose private data, make decisions on behalf of professionals or claim compliance/security guarantees.

## Maintaining the roadmap

Use the backlog IDs in future changes, tests and evidence records. Report implemented, technically checked, human-observed, compared, publicly released and known limitations separately. Document each approved release in a changelog and evaluation record; only make claims supported by actual documented evidence.

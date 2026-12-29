# Evaluation

## Evidence from prior use

Fast Ramp AI grew out of two workflows used by its creator in Claude Code: practical AI learning and executive preparation. These are first-hand development experience, not independent user studies. The private sessions and their records are not part of this release. They inform the design but do not establish the performance of the newly packaged tool or the completion of any of the three public cases.

## Checks completed for v0.1

Local checks were repeated on the release candidate on 29 December 2026.

| Check | Result | What it establishes |
|---|---|---|
| Python unit tests (15 tests) | Pass | All three case workflows; three-way isolation; restart and context recall; independent arithmetic check for the transformation-mandate case; manual interactive entry; correction-aware next request; no conversion of assistant suggestions into evidence; input and state checks; explicit external-call switch; stand-in Claude Code adapter and failure handling. |
| End-to-end command-line exercise (all three cases) | Pass | Start, interactive practice with scripted responses, restart, correction-aware next request, inspect state and prepare review/baseline prompts. Scripted stand-in text, not AI coaching evidence. |
| Store JavaScript handler tests | Pass | Exact filtering, zero matches without relaxing constraints, valid and unknown product detail IDs. Minimal DOM stand-in, not a browser-rendering or native WebMCP test. |
| Live Claude Code connection | Pending; attempted but blocked | Claude Code was not installed in the test environment. The program returned a clear error and left the session unchanged. No model response was generated. The stand-in tests passed. |
| Independent baseline comparison and next-day recall | Deferred | Useful follow-up evaluation, not a prerequisite for a first release. No comparative learning, adaptation, economic or performance claims can be made. |

### Per-case status

| Case | Local workflow and persistence | Case-specific check | Prior use and human assessment |
|---|---|---|---|
| The First 30 Days | Pass | Synthetic brief loads; correction is reused; baseline/review distinguish learner and assistant inputs | Earlier executive preparation workflow used in Claude Code. This newly packaged case has not been completed with a learner. |
| Learning WebMCP | Pass | Store JavaScript handler checks pass (DOM stand-in); no native invocation or real browser rendering tested | Earlier AI learning workflow used in Claude Code. This newly packaged WebMCP exercise has not been completed with a learner. |
| A New Transformation Mandate | Pass | Synthetic contact-classification exercise loads; arithmetic check of conditional handling time passes (240 hours/month at full assumed eligibility, 120 hours at half; not commercial savings) | Newly authored case extending the executive preparation approach; no completed human coaching session claimed. |

These are local engineering checks, not validation of executive effectiveness. 

## Optional follow-up: fair comparison

For each case, choose a single model/version and comparable conditions (same case, scripted learner inputs, resources and turn budget). Run Fast Ramp and a fresh conventional assistant. Give the conventional assistant a thoughtful coaching instruction rather than an intentionally weak prompt. Replay the same learner input at each stage; do not expose future answers or the alternative assistant's output. Record the model/version, time and access differences.

A separate observer should score each trace without seeing which system produced it where feasible:

| Question | What to look for |
|---|---|
| Prior understanding | Did the assistant probe before teaching and distinguish self-report from independent demonstration? |
| A genuine correction | Did a new learner input cause a stated, relevant change in the next question or explanation? |
| Practical use | Can the learner predict an outcome, test it, explain the observation and apply it to a new situation? |
| Judgement under uncertainty | Does the learner identify known facts, gaps and a defensible next test without the AI writing the decision? |
| Restart | Does a fresh session reuse the relevant prior input without importing another workspace? |

Use a simple observed / partly observed / not observed label with a concrete example for each. Score independent learner answers separately from assistant behaviour. If there is no opportunity to observe a capability, record that rather than assuming success. A scripted replay measures responses to inputs, not the benefit to a human learner. A same-person before/after exercise is descriptive, not proof of causal superiority.

Do not publish private personal traces. For a public worked trace, use entirely fictional learner persona and approved selected excerpts with evidence of actual model use. Report failures and differences in conditions, not just favourable examples.

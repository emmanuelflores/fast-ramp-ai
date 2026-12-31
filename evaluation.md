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

## Checks for v0.2

The original 15 Python tests and store-handler checks have been rerun unchanged. Eleven additional Python tests passed (26 Python tests total). Three scripted command-line rehearsals also passed: structured record, assessment opening, blocked coaching, one response, status, independent review and baseline separation. The new checks use fictional entries and scripted stand-ins. None requires a live model or a real company.

| Check | Result | What it establishes |
|---|---|---|
| Structured records | Pass | Claim status and required-field validation; optional gap/decision forms; all entries remain in the original session record; labels shown as learner-proposed; existing free-text input remains valid. |
| Session compatibility | Pass | Reading v0.1 does not rewrite it; an explicit v0.2 write preserves existing entries and upgrades the format. |
| Separate transfer workflow | Pass | Practice/decision prerequisite, distinct new scenario for each case, one submission, restart, space reservation, no new coach call during the assessment, snapshot checks, isolation and review separation. |
| Synthetic arithmetic | Pass | New membership and maintenance scenarios have consistent arithmetic. |
| Live model / human evaluation | Pending | No new authenticated model call, independent human completion, comparative learning outcome or retention result has been established. |

The separate transfer responses are learner-reported; pausing in-tool coaching does not prove the response was produced independently. An independent review is a prompt for assessment, not an automated test of mastery or evidence of actual executive effectiveness.

### Guided-interface usability checks

The command-line workflow and the new local browser interface use the same session engine, with no additional runtime dependencies or duplicate session store. The first learner response can be entered without an AI account or provider call.

| Check | Result | What it establishes |
|---|---|---|
| Python tests (34 total: 15 original, 11 v0.2 learning, 8 guided interface/HTTP) | Pass | First response, save/resume, isolation, structured record reuse, stale-write rejection, transfer gating, local-only HTTP controls, no automatic model call and actual launcher entry-point start/quit. |
| Node.js UI integration test | Pass | DOM stand-in drives the actual local HTTP server: choose a case, start, copy request, save coach/learner replies, return Home, resume, practise, decide, submit transfer, request review and quit. Clipboard is simulated. |
| Existing store-handler test | Pass | Existing simulated store exercises unchanged. |
| Native browser rendering and macOS/Windows double-click | Pending | Browser executable unavailable in the test environment; cannot claim visual/browser or native launcher validation. Shell syntax checked for macOS launcher; Python entry point and HTTP service ran locally. |
| Non-technical user trial | Pending | No measured installation time, usability rating or independent completion by a real user. |

The local interface limits HTTP access to its loopback address, checks the generated capability path, host and origin for requests, and serves only the bundled UI/practice lab. These controls are not a security sandbox or enterprise data protection solution. The fictional-only restriction remains.

## Optional follow-up: fair comparison

For each case, choose a single model/version and comparable conditions (same case, scripted learner inputs, resources and turn budget). Run Fast Ramp and a fresh conventional assistant. Give the conventional assistant a thoughtful coaching instruction rather than an intentionally weak prompt. Replay the same learner input at each stage; do not expose future answers or the alternative assistant's output. Record the model/version, time and access differences.

Administer the same new-scenario exercise independently after each coaching condition, without showing the solution or coaching trace. Report if the scenario was previously seen, repeat exposure, outside help or other differences. A separate observer should score each trace without seeing which system produced it where feasible:

| Question | What to look for |
|---|---|
| Prior understanding | Did the assistant probe before teaching and distinguish self-report from independent demonstration? |
| A genuine correction | Did a new learner input cause a stated, relevant change in the next question or explanation? |
| Practical use | Can the learner predict an outcome, test it, explain the observation and apply it to a new situation? |
| Judgement under uncertainty | Does the learner identify known facts, gaps and a defensible next test without the AI writing the decision? Do claim statuses match the evidence, and is the decision ready or premature? |
| Independent transfer | Does the new-scenario response stand on its own, correctly use the supplied evidence, and address alternatives and approval? Record not observed if it was not attempted; note any assistance or prior exposure. |
| Restart | Does a fresh session reuse the relevant prior input without importing another workspace? |

Use a simple observed / partly observed / not observed label with a concrete example for each. Score independent learner answers separately from assistant behaviour. If there is no opportunity to observe a capability, record that rather than assuming success. A scripted replay measures responses to inputs, not the benefit to a human learner. A same-person before/after exercise is descriptive, not proof of causal superiority.

Do not publish private personal traces. For a public worked trace, use entirely fictional learner persona and approved selected excerpts with evidence of actual model use. Report failures and differences in conditions, not just favourable examples.

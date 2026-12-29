# Fast Ramp AI

An AI tool that helps experienced professionals get up to speed in new roles, businesses and technologies, building on their existing expertise and learning through practical experience.

When a new role or technology demands results before you have the full picture, experience is an asset, but it does not remove the need to learn. Fast Ramp brings learning into the work: identify what you already know, investigate gaps, practise on a realistic task and make your own informed decision.

I built Fast Ramp AI after using Claude Code in my own professional learning and executive preparation. I wanted to build on experience rather than repeat familiar material, and to learn by working through practical problems. This release makes a small, reusable version of that approach available through three fictional cases.

## Who it is for

Experienced executives, consultants and professionals who need to learn while delivering. The tool does not assume that seniority proves knowledge of an unfamiliar domain.

| Application | Included in v0.1 |
|---|---|
| Joining a new business or role | **The First 30 Days:** understand slowing customer growth before committing resources. |
| Learning an unfamiliar AI technology | **Learning WebMCP:** use a fictional commerce lab to assess a potential technology pilot. |
| Taking on a new project, transformation mandate or client engagement | **A New Transformation Mandate:** evaluate an AI-assisted customer-service pilot with incomplete evidence. |

## What the tool does

- Creates a separate local workspace for each synthetic case.
- Keeps the user's stated experience, gaps, responses, corrections, practice and decisions in a persistent record.
- Uses that record in each coaching request. A correction or new gap is explicitly surfaced on the next turn.
- Asks for evidence of understanding rather than assuming expertise; the AI's responses are recorded separately and are not verified findings.
- Gives you a prompt for independent review and a matched-input conventional assistant comparison.
- Leaves the final recommendation and any decision to act with the professional.

The AI coaching is supplied by your chosen assistant; Fast Ramp manages the case and the context. Adaptation means reusing your feedback in later requests, not training or modifying the model.

## Quick start

Requires Python 3.10 or later. No additional Python libraries are needed. Download the repository, open a terminal in its root and run:

```sh
python3 fastramp.py cases
python3 fastramp.py start onboarding ../my-onboarding-session
python3 fastramp.py case ../my-onboarding-session
python3 fastramp.py run ../my-onboarding-session
```

By default, `run` opens an interactive manual coaching loop. Copy each prepared request into an approved AI assistant in a fresh conversation so only the prepared context is used, paste the reply back and enter your own response. Use `/done` on its own line to finish a pasted entry; `/quit` ends the session. No model is called automatically.

Alternatively, use individual commands to record a reply or a learner observation:

```sh
python3 fastramp.py reply ../my-onboarding-session
python3 fastramp.py record ../my-onboarding-session experience
python3 fastramp.py coach ../my-onboarding-session
```

For `reply` and `record`, paste your text, then finish input with EOF (Ctrl-D on macOS/Linux, Ctrl-Z then Enter on Windows). On each turn, record your own answer, correction, gap or practice result before asking for another response. Run `status` to see what has been recorded. Restarting the terminal does not reset a workspace.

### Use Claude Code directly (optional; live verification pending)

If you already have a supported Claude Code installation and are signed in with an approved account:

```sh
python3 fastramp.py run ../my-onboarding-session --claude --send-synthetic
```

This interactive mode sends the fictional case and recorded session to the configured Claude provider at each coaching turn and stores its response. Use `coach` instead of `run` for a single call. Use only synthetic, non-sensitive text. Review the case and session locally first. The command invokes Claude Code in restricted, non-interactive mode requesting that built-in and MCP tools, Chrome integration and session transcript persistence are disabled. This is not a security sandbox; managed settings and provider retention may still apply. If the installed CLI does not support these options or the request fails, use manual mode. See [Claude Code CLI reference](https://code.claude.com/docs/en/cli-reference). No API key is required by Fast Ramp itself; your Claude Code authentication, provider terms, model access and usage charges apply.

The provider connection is optional and has been tested with a stand-in, but a live authenticated call from this standalone release has not yet been verified. The manual coaching workflow is available now. The local program does not install, sign in or configure any service.

### Learn WebMCP

```sh
python3 fastramp.py start webmcp ../my-webmcp-session
python3 fastramp.py case ../my-webmcp-session
python3 fastramp.py run ../my-webmcp-session
```

Open [the fictional store lab](cases/learning-webmcp/store-lab.html) locally after the initial knowledge check. Predict, test, change a constraint and explain the result. The lab is a simulation of a structured tool call, not a native WebMCP implementation or live AI shopping assistant. Read the [case](cases/learning-webmcp/CASE.md) for the business decision and sources.

### Take on a new transformation mandate

```sh
python3 fastramp.py start mandate ../my-mandate-session
python3 fastramp.py case ../my-mandate-session
python3 fastramp.py run ../my-mandate-session
```

In this [fictional consulting case](cases/new-transformation-mandate/CASE.md), work through contact classification, a conditional time estimate and a bounded AI pilot. Revisit your recommendation when the underlying data label is challenged.

## Independent review

```sh
python3 fastramp.py review ../my-onboarding-session
python3 fastramp.py baseline ../my-onboarding-session
python3 -m unittest discover -s tests -v
```

For independent review, copy the review request into a separate assistant (for example, Codex in a separate session). The baseline command prints a conventional, thoughtful coaching request with the same case and learner inputs. Replay those inputs turn by turn in a fresh conversation for a fairer comparison. Do not include the Fast Ramp responses in that conversation.

The optional store-handler test uses Node.js: `node tests/test_store_lab.js`. The tests check local mechanics; they do not prove model quality or improved executive performance.

## Release status and limits

Version 0.1 is a working tool under active development for synthetic case practice. The two original Claude Code workflows have been used in personal professional learning and executive preparation. That experience informed Fast Ramp AI, but is not a formal assessment of the standalone release or the three public cases.

| Use case | Local workflow | End-to-end human case assessment |
|---|---|---|
| The First 30 Days | Passed | Related executive preparation workflow used privately; this public case has not been completed with a learner. |
| Learning WebMCP | Passed, including simulated store-handler checks | Related AI learning workflow used privately; this WebMCP exercise has not been completed with a learner. |
| A New Transformation Mandate | Passed, including conditional time calculations | New fictional case; human coaching assessment not yet run. |

The local tests verify isolated workspaces, persistence, interactive manual mode and correction-aware requests. The optional Claude Code connection has passed stand-in tests; live verification is pending. Native WebMCP execution is not included. Comparative learning outcomes, retention, faster onboarding and real business results have not been established. See [evaluation.md](evaluation.md) for details.

**Use fictional information only.** Do not enter employer or client information, personal records, credentials or confidential materials into the demo. Keep session workspaces outside this repository and do not commit, upload or share them. This demonstration is not ready for use with company data and is not an enterprise security or compliance solution. The tool does not send messages, transact, modify external systems or make decisions on your behalf.

Feedback on whether this is useful in real professional learning is welcome. No claims of measured performance improvement are made.

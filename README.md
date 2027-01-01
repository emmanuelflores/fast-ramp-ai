# Fast Ramp AI

An AI tool that helps experienced professionals get up to speed in new roles, businesses and technologies, building on their existing expertise and learning through practical experience.

When a new role or unfamiliar technology demands results before you have the full picture, Fast Ramp AI helps you identify what you already know, close relevant knowledge gaps, work through practical challenges and make informed decisions.

Behind this approach is a simple principle: **AI should make people better at their jobs, not just faster at completing tasks.**

Rather than simply providing answers, Fast Ramp AI encourages professionals to challenge assumptions, test their understanding in new situations and develop their own judgement.

I built Fast Ramp AI after using AI in my own professional learning and executive preparation. I believe learning is an iterative process: asking questions, exploring answers, applying what we learn and adapting our understanding through experience. This project brings that philosophy into practice.

## Development roadmap

The current release remains v0.2. See the [public roadmap](ROADMAP.md), [feature backlog](BACKLOG.md) and [proposed Release 0.3 plan](RELEASE-0.3-PLAN.md) for planned improvements and validation gates. These are planning documents, not claims of implemented capabilities or a new release.

## Who it is for

Experienced executives, consultants and professionals who need to learn while delivering. The tool does not assume that seniority proves knowledge of an unfamiliar domain.

| Application | Practice case |
|---|---|
| Joining a new business or role | **The First 30 Days:** understand slowing customer growth before committing resources. |
| Learning an unfamiliar AI technology | **Learning WebMCP:** use a fictional commerce lab to assess a potential technology pilot. |
| Taking on a new project, transformation mandate or client engagement | **A New Transformation Mandate:** evaluate an AI-assisted customer-service pilot with incomplete evidence. |

## What the tool does

- Creates a separate local workspace for each synthetic case.
- Keeps the user's stated experience, gaps, responses, corrections, practice and decisions in one persistent record. Optional structured forms make the basis for a claim, a gap or a decision explicit.
- Uses that record in each coaching request. A correction or new gap is explicitly surfaced on the next turn.
- Asks for evidence of understanding rather than assuming expertise; the AI's responses are recorded separately and are not verified findings.
- Presents a separate fictional transfer exercise after practice and a learner-authored decision. Coaching is paused while the response is pending.
- Gives you a prompt for independent review and a matched-input conventional assistant comparison; it does not certify competence.
- Leaves the final recommendation and any decision to act with the professional.

The AI coaching is supplied by your chosen assistant; Fast Ramp manages the case and the context. Adaptation means reusing your feedback in later requests, not training or modifying the model.

## Start here — no terminal commands needed for the guided interface

1. [Download the repository ZIP](https://github.com/emmanuelflores/fast-ramp-ai/archive/refs/heads/main.zip) and extract it. Keep the files together.
2. If needed, [install Python 3.10 or later](https://www.python.org/downloads/). No additional packages are required.
3. Double-click **Start Fast Ramp AI.command** (macOS) or **Start Fast Ramp AI.cmd** (Windows).
4. Your browser opens a local page with three learning situations. Choose one and describe the invented professional's existing expertise. Click **Save and start coaching**.
5. Copy the prepared request into a new conversation with an AI assistant you already use. Paste the reply back into Fast Ramp and respond in your own words.

You can close and resume a saved session from Home. The interface guides you through evidence, practical work, recommendations and the separate transfer exercise, with optional structured forms available as you need them. You do not have to remember commands. Click **Quit** when you finish; keep the launcher window open while using the app.

The first step works without an AI service. After that, the browser interface uses manual copy/paste into an AI assistant of your choice. No account, API key, provider configuration or automatic external model call is needed by Fast Ramp; the separate assistant's own terms, retention and costs apply.

The app runs a temporary HTTP server bound only to `127.0.0.1`; it is not a hosted website. Its randomly generated local address is private to the running app; do not share it. Sessions are saved in an ordinary `Fast Ramp AI Sessions` folder in your home directory, outside the source folder. Local records are not encrypted by this tool; your operating system, backups and sync settings determine storage access. Use fictional information only, and do not open the same session in two writers. The browser does not automatically discover or copy existing command-line workspaces.

If the browser does not open, copy the local address printed in the launcher window into a browser on the same computer. If your operating system blocks the unsigned launcher, do not disable its security protections. Run `python3 fastramp_app.py` (macOS/Linux) or `py -3 fastramp_app.py` (Windows; alternatively `python fastramp_app.py`) from the extracted folder. Python is the only runtime dependency. These are convenience launchers, not signed installers. See [START-HERE.txt](START-HERE.txt).

## Advanced: command-line workflow

The original command-line interface remains available. Open a terminal in the repository and run:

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

### Structure evidence, learning gaps and decisions (v0.2)

The existing free-text entries still work. Use the structured forms when a claim or gap could change your decision. All fields are learner-proposed, never verified by the program.

```sh
python3 fastramp.py template claim
python3 fastramp.py record ../my-onboarding-session claim
python3 fastramp.py template gap
python3 fastramp.py record ../my-onboarding-session gap
python3 fastramp.py template decision
python3 fastramp.py record ../my-onboarding-session decision
python3 fastramp.py status ../my-onboarding-session
```

Print the form, then paste it with each field completed on its own line. In the interactive loop, choose `claim`, `gap` or `decision` and paste the same completed form before `/done`. A claim must be structured; gaps and decisions may still be free text. Use only fictional material.

For example, in the onboarding case:

```text
STRUCTURED CLAIM
Status: case-supported
Claim: Customer losses increased across the two quarters.
Basis: The case lists 700 and 850 losses.
Next check: Examine why customers left before taking a budget decision.
```

- Claim status: `case-supported` (supported by the fictional brief), `reported` (attributed but not independently established), `assumed` (a working hypothesis) or `unknown`. These labels are proposals; the assistant should challenge them.
- Gap type: `knowledge`, `evidence`, `judgement` or `authority`. Explain the decision the gap affects and what you would do next.
- Decision: write your recommendation, basis, plausible alternative, material unknown, what is ready now, what is premature, next test and approval needed. The tool does not approve a recommendation or calculate a readiness score.

Status and coaching use the same session record, not a separate tracker. A v0.1 workspace is readable unchanged; the first explicit write upgrades its session format to v0.2 while preserving its original entries. Back up your workspace if you need to return to v0.1, which cannot open upgraded session files.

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

## Test your understanding in a new situation (v0.2)

After recording your own practical work (`practice`) and recommendation (`decision`), leave the coaching loop with `/quit` and open a different fictional challenge:

```sh
python3 fastramp.py assess ../my-onboarding-session
python3 fastramp.py record ../my-onboarding-session transfer
python3 fastramp.py review ../my-onboarding-session
```

Do the new task in your own words, without coach hints or outside assistance. It is a one-response exercise, not a timed or proctored examination. Record whether you used help; if you did, state what. Fast Ramp does not verify this or certify performance. The scenario is not included in earlier coaching requests, and local coaching, ordinary record writes and review are blocked until you submit your response. You can reopen the same prompt with `assess` if interrupted. If you cannot complete it, submit what you attempted and say what is missing; do not invent a result. A submitted response cannot be replaced through the normal workflow. The case files are public, and the tool cannot prevent you from opening them or using other resources. Leave at least two free entries in your session (one for the exercise and one for your response).

One new scenario is included for each original case: membership growth, structured travel information, and triaging maintenance requests. These are independent practice opportunities, not evidence that the learner has mastered the original topic.

## Independent review

```sh
python3 fastramp.py review ../my-onboarding-session
python3 fastramp.py baseline ../my-onboarding-session
python3 -m unittest discover -s tests -v
```

For independent review, copy the review request into a separate assistant (for example, Codex in a separate session). It checks the reasoning, proposed claim statuses and decision readiness, and separately asks for an assessment of the new-scenario response if submitted. The baseline command prints a conventional, thoughtful coaching request with the same original case and learner inputs. Replay those inputs turn by turn in a fresh conversation for a fairer comparison. Do not include the Fast Ramp responses or transfer prompt and answer during coaching replay. Give the baseline learner the same transfer scenario separately, under comparable conditions.

The optional store-handler test uses Node.js: `node tests/test_store_lab.js`. The local guided interface DOM stand-in integration test is `node tests/test_app_ui.js` (Node.js 18+). Neither is required to use the tool. These tests check local mechanics and simulated UI interactions, not native-browser visual behaviour, model quality or improved executive performance.

## Release status and limits

Version 0.2 is a working tool under active development for synthetic case practice. The two original Claude Code workflows have been used in personal professional learning and executive preparation. That experience informed Fast Ramp AI, but is not a formal assessment of the standalone release or the three public cases.

| Use case | Local workflow | End-to-end human case assessment |
|---|---|---|
| The First 30 Days | Passed | Related executive preparation workflow used privately; this public case has not been completed with a learner. |
| Learning WebMCP | Passed, including simulated store-handler checks | Related AI learning workflow used privately; this WebMCP exercise has not been completed with a learner. |
| A New Transformation Mandate | Passed, including conditional time calculations | New fictional case; human coaching assessment not yet run. |

The local tests verify isolated workspaces, persistence, interactive manual mode, correction-aware requests, structured learner records, compatibility with v0.1 sessions, transfer and the guided local interface workflow. Native visual/browser testing and macOS/Windows double-click launcher testing remain pending. They do not validate human learning or model judgement. The optional Claude Code connection has passed stand-in tests; live verification is pending. Native WebMCP execution is not included. Comparative learning outcomes, retention, faster onboarding and real business results have not been established. See [evaluation.md](evaluation.md) for details.

**Use fictional information only.** Do not enter employer or client information, personal records, credentials or confidential materials into the demo. Keep session workspaces outside this repository and do not commit, upload or share them. This demonstration is not ready for use with company data and is not an enterprise security or compliance solution. The tool does not send messages, transact, modify external systems or make decisions on your behalf.

Feedback on whether this is useful in real professional learning is welcome. No claims of measured performance improvement are made.

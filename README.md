<div align="center">

![Conceptual illustration of coordinated multi-agent engineering work](assets/hero.png)

# 神机百炼 / skill-forge-public

**Skill Forge 1.2.1 · Reloaded**

**Templates, skills, and handoff contracts for running multiple coding agents without losing track of who changed what.**

[简体中文](README.zh-CN.md) · **English** · [Quickstart](docs/QUICKSTART.md) · [Architecture](docs/ARCHITECTURE.md)

![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-6c63ff)
![Codex first](https://img.shields.io/badge/Codex-first-14b8a6)
![Optional OpenCodex reference](https://img.shields.io/badge/OpenCodex-optional_reference-d9a441)

</div>

## Infinite mode

An executor might stop at a plan when one authorized receipt is still missing. A second run might repeat a check that already passed. [Infinite](docs/RUNTIME-CONTRACT.md#infinite) helps each role spot the difference and work toward the original acceptance criteria. Executors close authorized gaps. Controllers return new engineering work to executors. PMs collect results. Deliver once the required checks, independent review, receipts and closeout are complete. A pause, refusal, exhausted limit or unknown side effect stops the affected action.

Try [one reversible task](docs/QUICKSTART.md) in a test copy under a new order. Record acceptance criteria, recipient, deadline and budget. Try a complete case, then one missing an authorized receipt. Direct parents keep receiving in the active turn. Save a checkpoint by default when only an independent report remains. Test live delivery before trying event suspension. An extra check for premature stopping requires separate stability evidence for your combination, high effort or above, and explicit authorization and opt-in. When switching it off, preserve active contracts, pending work and usage.

**Blocked by a missing permission, overdue input or a broken channel?** Pause the affected step. Record what is missing, who can resolve it, the remaining budget and when to resume. Hand it to the authorized decision maker if the order calls for escalation. Never build a complex workaround just to keep moving. A host must deliver events to the active turn before you can use event suspension. A terminal waiting for a file cannot do that on its own.

See [local observations and checks to run yourself](docs/RUNTIME-CONTRACT.md#local-evidence). The workflow uses your existing tools and preserves roles, effort and deadlines. Local results do not predict wake-up reliability or runtime cost.

## Why this exists

Two coding agents edit the same area in parallel and step on each other's changes. Or a handoff comes back as "done, tests pass"—without saying which files moved, which inputs ran, or what stayed untested—so you end up digging through chat logs and stray diffs to reconstruct the state.

`skill-forge-public` addresses that failure mode with plain-text engineering rules, ten focused skills, and adapter references. It is not a background scheduler or an orchestration daemon. Start with a short charter and one bounded task; add roles only when parallel work justifies the coordination cost.

Standalone gives the executor room to finish an authorized, isolated work package and gives the controller concrete evidence for acceptance. Use [the guide for engineering leads](docs/AUTONOMOUS-GOVERNANCE.md) to adapt the checks, review and handoff to your project. The core workflow works with local tools and does not require a particular host or dispatcher.

### Choose a path

- **Standalone · L1/L2 and toolchains for desktop applications.** Follow the [quickstart](docs/QUICKSTART.md) for the core workflow with zero Bridge installation, runtime or test dependency. The downstream daytime gate never applies to Standalone.
- **Reloaded · L3/L4.** Adopt the [optional guide](optional/reloaded/README.md) for heavy projects that need slot isolation, controlled receipts and bounded delegation. Requires `HexaHarbor Agent Bridge >=0.2.0,<0.3.0`, with **0.2.0** as the first validated dependency baseline. The [daytime gate](optional/reloaded/SMOKE.md) applies only to downstream multi-slot adoption before first unattended overnight use or after a material host, lane or write-permission change invalidates the evidence.

## What you get

| Failure mode | What the kit provides |
| --- | --- |
| Agents colliding on the same files | Explicit dependencies, isolated write scopes, one integration owner, and a single ledger writer |
| Re-explaining project rules every turn | A short [project charter](templates/project/AGENTS.md) with pointers to role-specific detail |
| Vague "done" handoffs | Fixed inputs, acceptance criteria, substantive receipts, and explicit `Unknown` / `NotRun` states |
| Risky updates and silent overwrites | `before` / `candidate` / `after` records, drift checks, and diff-scoped recovery steps |

### Ten reusable skills

Choose the skills your project uses. Follow the [installation layout](docs/PACKAGES.md#installation) to keep linked skills, references, licenses and source records together.

| Skill | Focus |
| --- | --- |
| [`forge-writing-for-agents`](skills/forge-writing-for-agents/SKILL.md) | Writing agent rules, handoff entries, and skill instructions |
| [`forge-code-review`](skills/forge-code-review/SKILL.md) | Spec-and-evidence review of frozen candidates and diffs |
| [`forge-diagnosing-bugs`](skills/forge-diagnosing-bugs/SKILL.md) | Layer-by-layer fault isolation from raw evidence |
| [`forge-domain-modeling`](skills/forge-domain-modeling/SKILL.md) | Clarifying ambiguous terms, states, and authority boundaries |
| [`forge-work-goal`](skills/forge-work-goal/SKILL.md) | Estimate conventional engineering effort at eight productive hours per person-day, and report calendar duration and model usage separately |
| [`forge-pm-management`](skills/forge-pm-management/SKILL.md) | Initializing a PM and binding its actual receiving channel |
| [`forge-work-dispatch`](skills/forge-work-dispatch/SKILL.md) | Freezing work orders, routing tasks, and collecting receipts |
| [`forge-agent-recovery`](skills/forge-agent-recovery/SKILL.md) | Resume the same native agent after a transient 429, 502, or the specified model-capacity message. All three share the work order’s limit of up to 3 attempts. |
| [`forge-ledger-reconcile`](skills/forge-ledger-reconcile/SKILL.md) | Reconciling project tracking entries against verified task evidence |
| [`forge-feedback`](skills/forge-feedback/SKILL.md) | Accumulating local project lessons and delivering batched updates at a fixed cut-off |

## Optional controller handoff

Use [controller handoff](optional/forge-controller-handoff/SKILL.md) for an authorized change of controller. Install the entire optional skill folder through your project's skill mechanism and fill the [project binding template](optional/forge-controller-handoff/binding.md) locally. It covers recording the outgoing state, a read-only cold-start check, and the authorized transfer of sole write authority. The core skills do not require this optional module. PM readiness never transfers control.

## Roles and flow

```mermaid
flowchart LR
    U[Your goal] --> C[Engineering controller]
    C --> P[Project manager]
    P --> E[Implementation agents]
    P --> R[Independent reviewer]
    E --> H[Evidence and handoff]
    R --> H
    H --> C
```

- **Controller** owns scope, trade-offs, acceptance, and the authoritative ledger. Delegate work that can be accepted independently, and hand newly discovered implementation or follow-up checks back to the execution side.
- **PM** (optional) binds the real execution and receiving contract via [`forge-pm-management`](skills/forge-pm-management/SKILL.md), then runs work orders through [`forge-work-dispatch`](skills/forge-work-dispatch/SKILL.md). Keep both skill directories and their `references/` together when using a PM.
- **Executors** deliver complete work packages (implementation, focused checks, and evidence) inside their assigned paths.
- **Independent reviewer** is added only when risk or project rules call for one, and must come from an instance that did not implement the candidate.

Small tasks do not need all four roles.

## Try one reversible task first

```bash
git clone https://github.com/WeiBeta/skill-forge-public.git
cd skill-forge-public
```

The [quickstart](docs/QUICKSTART.md) walks through setup. The [sample work order](examples/task.md) describes a parser change. To try it, start with a small parser and tests in a copy of your project, or create a minimal fixture there. The parser should accept `ready` and `held`. The task is to reject a missing status while keeping both valid cases working.

1. From the clean Skill Forge checkout, run `python scripts/public_package.py verify .` with Python 3.10 or later. This checks the files against the [public manifest](docs/PACKAGES.md).
2. In your **test copy**, adapt the [charter](templates/project/AGENTS.md) to the project's existing rules. Use your harness's project-local installation method and check that its destination is inside the copy. If your harness only supports user-level skills, use a separate test profile with its own skill directory. Confirm that the harness loads the skills from the location you chose.
3. Give the executor the parser and its contract tests as its write scope. Ask for the exact change, the results for all three cases, and anything it could not run.
4. Compare the result with the starting copy. To undo the trial in a working project, preserve later edits, restore the changes you can attribute to the trial, and check the affected files against their original state. The [recovery guide](docs/DEPLOYMENT-RECOVERY.md) covers this comparison.

## Two routes and PM selection

Use your project's routing table to match model capability to the task and identify who can decide whether to escalate. See the [model-selection guide](docs/WORK-DISPATCH-MODELS.md).

- **Native Codex.** The [native adapter](adapters/codex-native/README.md) shows how to check which tools and configuration fields your installation supports.
- **Third-party models.** The [optional OpenCodex reference](adapters/opencodex/README.md) explains how to validate a routing layer. Its example wait settings apply to the versions listed there.
- **Collecting results.** The direct parent receives native results in an active turn, including a controller authorized to dispatch directly. Without reliable events, a third-party PM uses only authorized, bounded waits or precise checks for a known child. A Bridge PM pulls the known task's result from the dispatching instance and checks for pauses between windows. When only an independent PM report is pending, the controller normally saves a checkpoint and resumes on substantive input or handoff. See the [receiving contract](skills/forge-pm-management/references/reception.md).

## What to check locally

The package verifier checks the files you received. On your own host, verify that the skills load, an executor can return a result, and a saved change can be restored. The [validation guide](docs/VALIDATION.md) and [runtime contract](docs/RUNTIME-CONTRACT.md) explain what evidence to keep. Mark a check `NotRun` if you skipped it, and an outcome `Unknown` if you lack the evidence to decide.

## Repository layout

| Path | Contents |
| --- | --- |
| [`templates/project/`](templates/project/AGENTS.md) | Project charter template, role guides, management protocol, and empty ledgers |
| [`skills/`](skills/forge-work-dispatch/SKILL.md) | Ten engineering skills and their supporting references |
| [`optional/`](optional/reloaded/README.md) | [Controller handoff skill](optional/forge-controller-handoff/SKILL.md) and Reloaded adoption documents |
| [`examples/`](examples/task.md) | Synthetic work-order example for a small, reversible task |
| [`adapters/`](adapters/codex-native/README.md) | Codex-native route and optional OpenCodex reference |
| [`docs/`](docs/QUICKSTART.md) | Quickstart, architecture, runtime contract, permissions, validation, recovery, and upstream notes |
| [`scripts/`](docs/PACKAGES.md) | Standalone bundle verifier and reproducible ZIP builder (`scripts/public_package.py`) |

## Public edition and contributing

`skill-forge-public` is a generated public edition containing reusable methods, synthetic examples, and its own manifest (`PUBLIC-MANIFEST.json`). Customer deployments, operational logs, credentials, and recovery archives never enter this repository.

Issues and improvement proposals are welcome. Provide a minimal, sanitized reproduction and the behavior you expected, separating static checks from runtime observations. Accepted changes are integrated into the single maintained source first and then regenerated into this public repository.

## License and origins

Original and adapted skill-forge content is licensed under [GNU AGPL v3 only](LICENSE). Selected foundational methods originate from [Matt Pocock's skills](https://github.com/mattpocock/skills) and retain their [MIT license and attribution](third_party/mattpocock/LICENSE.txt). See [docs/UPSTREAM.md](docs/UPSTREAM.md) for the pinned upstream baseline and modification boundaries.

*The cover image (`assets/hero.png`) is a conceptual illustration generated for this project; it is not a product screenshot or performance evidence.*

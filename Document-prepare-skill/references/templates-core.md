# Core Documentation Templates

Reference templates for the four foundational pre-development documents: `prd.md`, `phases.md`, `rules.md`, and `memory.md`. Replace every bracketed placeholder with project-specific details, or tag unknowns with `[Assumption: ...]`.

---

## 1. `docs/prd.md` (Product Requirements Document)

Defines **WHAT** is being built and **WHY**. Keep it concise, MVP-focused, and free of low-level implementation details.

**Triggers:** "Create PRD", "Create prd.md", "product requirements", "define project requirements".

```md
# PRD - [Project Name]

**Team:** [Team Name]
**Version:** 0.1
**Last Updated:** [Date/Time]
**Hackathon:** [Hackathon Name]
**Track:** [Track]

## 1. One-Line Pitch

[One clear sentence explaining who uses it, what it does, and why it matters.]

## 2. Problem Statement

[Explain the specific pain point.]

## 3. Why This Problem Matters

[Explain the impact and urgency.]

## 4. Target Users

- **Primary User:** [Specific persona]
- **Secondary Users:** [List if relevant]
- **Current Struggles:** [What fails today]

## 5. Solution Overview

[Explain the proposed solution and how it solves the problem.]

## 6. Core User Journey

1. User [action].
2. System [processing].
3. System [result].
4. User [next action / outcome].

## 7. MVP Requirements (Must-Have)

- [ ] FR-01: [Requirement]
- [ ] FR-02: [Requirement]
- [ ] FR-03: [Requirement]

### Nice-to-Have (Only After MVP Works)

- [ ] FR-04: [Optional enhancement]

## 8. Non-Functional Requirements

- **Performance:** [Response time / throughput target]
- **Reliability:** [Fallback behavior and uptime expectations]
- **Security & Privacy:** [Data handling, auth, secrets rules]
- **Accessibility:** [Usability baseline]

## 9. Technology Requirements

[List required stack, APIs, or models.]

## 10. Success Criteria

- [ ] Core demo works end-to-end.
- [ ] Main user problem is clearly solved.
- [ ] All must-have MVP requirements function.
- [ ] Demo repeats reliably three consecutive times.

## 11. Out of Scope

Intentionally excluded for this hackathon:

- [Feature]
- [Feature]

## 12. Risks and Fallbacks

| Risk | Impact | Fallback | Owner |
| --- | --- | --- | --- |
| [Risk] | High / Med / Low | [Fallback action] | [Name] |

## 13. Open Questions

- [ ] [Question and who resolves it]
```

---

## 2. `docs/phases.md` (Time-Boxed Execution Plan)

Defines **WHEN** and **HOW** the project will be built. Every phase needs time, objective, owners, deliverables, exit criteria, and fallback plan.

**Triggers:** "Create phases", "Create phases.md", "development plan", "project timeline", "hackathon execution plan".

```md
# Phases - [Project Name]

**Event Duration:** [24 / 36 / 48 Hours]
**Feature Freeze:** [Time]
**Submission Buffer:** [Time]

## Phase 0 - Setup and Alignment

**Time:** 0:00 - 1:00
**Owners:** All team members

- **Goal:** Align the team on one clear MVP and workspace.
- **Deliverables:** `prd.md`, roles assigned, repo created, `.env.example` added.
- **Exit Criteria:** Every teammate can explain the project in 30 seconds.
- **Fallback:** Cut optional roles/tools and start directly with core stack.

## Phase 1 - Planning and Architecture

**Time:** [Start - End]
**Owners:** [Names]

- **Goal:** Lock user flow, architecture, and API contract so work can parallelize.
- **Deliverables:** Wireframe, `architecture.md`, `api-contract.md`, `tasks.md`.
- **Exit Criteria:** Team agrees on one complete end-to-end user journey.
- **Fallback:** Use a single monolith/mocked API to unblock UI immediately.

## Phase 2 - Working Skeleton

**Time:** [Start - End]
**Owners:** [Names]

- **Goal:** Build the minimal path: Input -> Processing -> Output.
- **Deliverables:** End-to-end prototype running locally.
- **Exit Criteria:** A teammate can complete the main user journey with real or mocked data.
- **Fallback:** Hardcode one realistic sample payload to prove the UI flow.

## Phase 3 - Core Development

**Time:** [Start - End]
**Owners:** [Names]

- **Goal:** Complete all must-have MVP requirements (`FR-01` to `FR-03`).
- **Deliverables:** Functional MVP with real logic/integrations.
- **Exit Criteria:** All critical PRD requirements work end-to-end.
- **Fallback:** Replace unstable integrations with deterministic fallback logic.

## Phase 4 - Integration and Testing

**Time:** [Start - End]
**Owners:** [Names]

- **Goal:** Stabilize, deploy, and eliminate demo-breaking bugs.
- **Deliverables:** Integrated app, deployed URL, passed `test-plan.md` smoke test.
- **Exit Criteria:** Core demo succeeds multiple consecutive times on the target environment.
- **Fallback:** Freeze on local build with recorded backup video.

## Phase 5 - Polish and Demo Preparation

**Time:** [Start - End]
**Owners:** [Names]

- **Goal:** Make the product clear, credible, and compelling for judges.
- **Deliverables:** `demo.md`, `pitch.md`, `README.md`, screenshots, backup video.
- **Exit Criteria:** Team runs the full demo and pitch smoothly within the time limit.
- **Fallback:** Trim slide count and focus purely on the live/backup demo.

## Phase 6 - Freeze and Submission

**Time:** [Start - End]
**Owners:** All team members

- **Goal:** Protect the working build and submit on time.
- **Rules:** Bug fixes, reliability tweaks, and demo prep only. No new major features.
- **Deliverables:** Final submission link, backup demo, clean repository.
- **Exit Criteria:** Submission confirmed before the deadline.
```

---

## 3. `docs/rules.md` (Team Working Agreement)

Defines **HOW THE TEAM WORKS**. This is an internal agreement, not the official hackathon rulebook.

**Triggers:** "Create team rules", "Create rules.md", "project rules", "coding rules".

```md
# Team Rules - [Project Name]

## Mission

Deliver a stable, focused, rubric-aligned MVP with one excellent demo path.

## Communication

- Channel: [Slack / Discord / WhatsApp]
- Sync every [60-90 minutes] using: Done / Next / Blocked.
- Ask for help if blocked longer than [20-30 minutes].

## Scope Control

- No new feature enters the MVP unless it directly strengthens the core solution.
- Capture extra ideas in a parking lot for post-hackathon or nice-to-have review.
- Must-have requirements always outrank polish or optional features.

## Git Workflow

- Never push secrets or commit `.env`.
- Use focused branches and descriptive commit messages.
- Pull and test before major merges.
- Avoid refactoring working code near the deadline.

## Engineering

- Build the simplest solution that satisfies `prd.md`.
- Handle loading, empty, and error states cleanly.
- Keep API formats synced with `api-contract.md`.
- Test immediately after integration.

## AI Usage

- Read `docs/memory.md`, `docs/prd.md`, and `docs/rules.md` before major AI-assisted edits.
- Review and test all AI-generated code before merging.
- Never ship code the team cannot explain to judges.
- Never paste API keys or private credentials into prompts.

## Demo Protection (Post Feature Freeze)

- **Allowed:** Bug fixes, reliability fixes, copy/UI polish, demo prep.
- **Not allowed:** Major new features, architecture rewrites, unnecessary refactoring.

## Emergency Rule

If a critical feature remains blocked:

1. Isolate the exact failure.
2. Decide quickly: fix, simplify, or replace.
3. Activate the fallback plan.
4. Protect the core demo path.
```

---

## 4. `docs/memory.md` (Persistent Project Context)

Compact handoff file for returning teammates and AI coding agents. Update at meaningful checkpoints; never turn it into a raw chat log.

**Triggers:** "Create memory", "Create memory.md", "project memory", "AI context file", "handoff document".

```md
# Project Memory - [Project Name]

**Last Updated:** [Date/Time]

## Product in One Sentence

[One-line project pitch.]

## Current MVP Status

- **Working:** [Verified working features]
- **In Progress:** [Active features + owner]
- **Broken / Blocked:** [Issue + status]
- **Next Milestone:** [Next checkpoint]

## Architecture Summary

- **Frontend:** [Stack and directory]
- **Backend:** [Stack and directory]
- **Database:** [Technology]
- **AI / External APIs:** [List]
- **Deployment:** [Status / URL]

## Important Paths

| Path | Purpose |
| --- | --- |
| `[path]` | [Purpose] |

## API Summary

| Endpoint | Input | Output |
| --- | --- | --- |
| `[METHOD /path]` | [Brief input] | [Brief output] |

## Important Decisions

| Decision | Reason | Owner |
| --- | --- | --- |
| [Decision] | [Why] | [Name] |

## Known Issues

| Issue | Status | Workaround |
| --- | --- | --- |
| [Issue] | Open / Monitoring | [Workaround] |

## Fallback Strategy

[Backup plan if external APIs, DB, or deployment fail.]

## Next Actions

1. [Action + owner]
2. [Action + owner]
3. [Action + owner]

## AI Agent Instructions

Before modifying this project:

1. Read `docs/memory.md`, `docs/prd.md`, and `docs/rules.md`.
2. Read `docs/architecture.md` and `docs/api-contract.md` for technical work.
3. Respect recorded decisions and constraints.
4. Do not overwrite working functionality unnecessarily.
5. Update this file after major checkpoints (what changed, what works, what is broken, next action, owner).
```

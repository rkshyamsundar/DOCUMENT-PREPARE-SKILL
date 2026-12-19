---
name: document-prepare-skill
description: Prepare lean, project-specific, actionable Markdown documentation for hackathons and rapid MVP builds (prd.md, phases.md, rules.md, memory.md, architecture.md, api-contract.md, tasks.md, decisions.md, test-plan.md, demo.md, pitch.md, README.md). Use when the user asks to create hackathon documentation, plan a project before coding, generate a PRD/phases/rules/memory/architecture/API contract/task breakdown/demo/pitch/test plan, create an AI coding agent context file, or turn a rough idea into a structured project workspace.
---

# Document-prepare-skill

A lightweight hackathon documentation operating system that transforms a rough idea into the minimum set of clear, consistent, immediately actionable Markdown documents a team and its AI coding agents need to build fast, protect scope, and deliver a reliable demo.

## Core Philosophy

Documentation supports development and never replaces it. Create only the documents needed for the project's current stage, keep them short enough to read in minutes, and ensure every document points to the same MVP and demo path.

## When to Use

Trigger this skill when the user asks to:

- Turn a hackathon idea, problem statement, or partial brief into project docs.
- Create or update any individual doc: `prd.md`, `phases.md`, `rules.md`, `memory.md`, `architecture.md`, `api-contract.md`, `tasks.md`, `decisions.md`, `test-plan.md`, `demo.md`, `pitch.md`, or `README.md`.
- Prepare a full pre-development documentation set before coding begins.
- Create a handoff or persistent context file for returning teammates or AI coding agents.
- Audit or validate an existing hackathon `docs/` folder for completeness, leaked secrets, or consistency.

Do not generate all 11 documents automatically unless requested. Recommend the smallest useful set for the team's time budget.

## Recommended Workspace Layout

```text
project-root/
├── README.md
├── .env.example
├── docs/
│   ├── prd.md
│   ├── phases.md
│   ├── rules.md
│   ├── memory.md
│   ├── architecture.md
│   ├── api-contract.md
│   ├── tasks.md
│   ├── decisions.md
│   ├── test-plan.md
│   ├── demo.md
│   └── pitch.md
├── frontend/
├── backend/
└── assets/
```

## Document Selection & Generation Order

Select documents based on the user's request and event duration:

| Mode | Documents to Generate | When to Use |
| --- | --- | --- |
| Single doc | Only the requested file | User names a specific doc (e.g., "Create `prd.md`") |
| Minimal 24-hour | `prd.md`, `phases.md`, `rules.md`, `memory.md`, `demo.md` | Short sprints where speed dominates |
| Core pre-dev | `prd.md`, `phases.md`, `rules.md`, `memory.md` | Minimum foundation before writing code |
| Full pre-dev | `prd.md`, `phases.md`, `rules.md`, `architecture.md`, `api-contract.md`, `memory.md`, `tasks.md` | Teams building frontend/backend in parallel or with AI agents |
| Final stretch | `test-plan.md`, `demo.md`, `pitch.md`, `README.md` | Integration, testing, judging, and submission prep |

Always generate multiple documents in dependency order so downstream docs stay grounded in upstream decisions:

1. `prd.md` (WHAT and WHY)
2. `phases.md` (WHEN and HOW we build)
3. `rules.md` (HOW the team works)
4. `architecture.md` (HOW the system works)
5. `api-contract.md` (HOW components communicate)
6. `memory.md` (CURRENT project context and handoff state)
7. `tasks.md` (WHO builds WHAT next)
8. `decisions.md`, `test-plan.md`, `demo.md`, `pitch.md`, `README.md`

## Template References

Read the matching reference file before generating a document so every section stays crisp and consistent:

- Core docs (`prd.md`, `phases.md`, `rules.md`, `memory.md`): `references/templates-core.md`
- Technical docs (`architecture.md`, `api-contract.md`, `tasks.md`, `decisions.md`): `references/templates-technical.md`
- Delivery docs (`test-plan.md`, `demo.md`, `pitch.md`, `README.md`, `.env.example`): `references/templates-delivery.md`

## Workflow

### Step 1: Identify Requested Document(s)

Map the user's request to the exact filename(s) above. Confirm whether they want a single file, a targeted bundle, or a full workspace pack.

### Step 2: Gather Context Without Friction

Extract available project details from the prompt, attached files, or existing docs:

- Project name, hackathon name/track, and duration (e.g., 24h / 36h / 48h)
- Problem statement, target user, and core solution
- MVP must-have features and explicit out-of-scope items
- Team size/roles and planned technology stack
- Current build state (working, in progress, blocked)

Do not stall with unnecessary questionnaires. When non-critical details are missing, proceed immediately using clearly tagged assumptions instead of inventing confirmed facts:

```text
[Assumption: Hackathon duration is 24 hours with a 2-hour submission buffer.]
```

Only pause to ask if the core problem or project idea itself is completely absent.

### Step 3: Generate Project-Specific Content

Write complete, ready-to-save Markdown files grounded in the actual project. Never output generic blank templates unless the user explicitly asks for reusable templates.

Apply these quality standards to every file:

- **Specific:** Tie requirements, endpoints, tasks, and demo steps to the real product.
- **Concise:** Keep hackathon docs scannable and action-oriented, not enterprise specs.
- **Honest:** Never describe planned features as implemented or claim unbuilt capabilities in `demo.md` or `pitch.md`.
- **Actionable:** Give phases clear exit criteria and fallbacks; give tasks a single owner, status, and dependency.
- **Protected:** Enforce feature freeze, testing, backup demo, and submission buffers in the final hours.

### Step 4: Check Cross-Document Consistency

Before delivering output, verify that all referenced documents align:

- `prd.md` MVP features match `architecture.md` components and `tasks.md` must-have items.
- `phases.md` fits the real event duration and reserves time for testing, demo prep, and submission.
- `api-contract.md` endpoints match the data flow in `architecture.md` and summaries in `memory.md`.
- `memory.md` reflects current reality (working vs. in progress vs. blocked), never acting as a raw chat log.
- `demo.md` and `pitch.md` show only working or clearly labeled planned MVP capabilities.

### Step 5: Format the Output & Validate

Start each single-file response with:

```text
Creating: docs/<filename>
```

Followed by the complete file content ready to save directly.

For multiple files, list them first:

```text
Creating:

1. docs/prd.md
2. docs/phases.md
3. docs/rules.md
4. docs/memory.md
```

Then output each file separately with a clear filename header so contents are never mixed.

When working inside a local repository or sandbox workspace, you can also run the bundled validator script to check generated docs for missing files, leftover template placeholders, or leaked secrets:

```bash
python3 scripts/validate_docs.py path/to/project-root
```

## AI Coding Agent Integration

When generating documentation for AI-assisted builds, include explicit context-loading instructions in `memory.md` and `rules.md`:

- Before major changes, read `docs/memory.md`, `docs/prd.md`, and `docs/rules.md`.
- Before backend, frontend, or integration work, also read `docs/architecture.md` and `docs/api-contract.md`.
- Do not let AI agents replace working architecture without a recorded reason, add unnecessary dependencies, expand MVP scope unapproved, delete working code, or invent requirements.
- Require human review and testing of AI-generated code, and update `memory.md` only at meaningful checkpoints (what changed, what now works, what is broken, next action, owner).

## Security Rules

Never place secrets, API keys, passwords, bearer tokens, private credentials, or sensitive personal information inside any Markdown file.

- Store actual secrets only in `.env` (gitignored).
- Document only empty variable names in `.env.example` (e.g., `API_KEY=`, `DATABASE_URL=`).

## Gotchas

- **Over-documenting:** Generating all 11 files for a 24-hour sprint wastes build time. Default to the smallest useful set.
- **Vague phases or tasks:** "Build backend" is unusable. Write concrete deliverables, owners, and verifiable exit criteria.
- **Stale `memory.md`:** A 10-page chat log breaks handoffs. Keep `memory.md` compact and prune resolved noise.
- **Hallucinated progress:** Never mark features complete in `memory.md` or pitch them as live unless confirmed working.
- **Drift between docs:** Reconcile `prd.md`, `architecture.md`, `api-contract.md`, `tasks.md`, and `demo.md` whenever scope pivots.

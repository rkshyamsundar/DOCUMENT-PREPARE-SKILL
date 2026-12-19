# DOCUMENT-PREPARE-SKILL

# Document-prepare-skill

A lightweight, AI-ready skill for turning a hackathon idea into the minimum set of clear, consistent, actionable Markdown documents a team needs to build fast, protect scope, and deliver a reliable demo.

Refined from the original **Hackathon Document Prepare** guide into a modular, progressive-disclosure skill package with templates and an automated documentation validator.

## What's Inside

```text
Document-prepare-skill/
├── README.md                          # Repository overview and usage guide
├── SKILL.md                           # Main skill instructions and routing rules
├── references/
│   ├── templates-core.md              # prd.md, phases.md, rules.md, memory.md
│   ├── templates-technical.md         # architecture.md, api-contract.md, tasks.md, decisions.md
│   └── templates-delivery.md          # test-plan.md, demo.md, pitch.md, README.md, .env.example
└── scripts/
    └── validate_docs.py               # Validator for secrets, placeholders, and core docs
```

## Supported Documents

| Stage | Documents | Purpose |
| --- | --- | --- |
| Core Pre-Dev | `prd.md`, `phases.md`, `rules.md`, `memory.md` | Minimum foundation before coding starts |
| Technical Alignment | `architecture.md`, `api-contract.md`, `tasks.md`, `decisions.md` | Parallel frontend/backend work and decision tracking |
| Delivery & Judging | `test-plan.md`, `demo.md`, `pitch.md`, `README.md`, `.env.example` | Stability checks, repeatable demo, pitch, and repo setup |

### Recommended Modes

- **Single doc:** Generate only the exact file requested.
- **Minimal 24-hour mode:** `prd.md`, `phases.md`, `rules.md`, `memory.md`, `demo.md`.
- **Full pre-development mode:** `prd.md`, `phases.md`, `rules.md`, `architecture.md`, `api-contract.md`, `memory.md`, `tasks.md`.

## Quick Start

### Use as an Agent Skill

1. Extract this archive into your skills directory (for example, `skills/Document-prepare-skill/`).
2. Ensure your agent framework reads `SKILL.md` (with its YAML frontmatter `name` and `description`).
3. Prompt the agent with your project context:

```text
Use Document-prepare-skill to prepare the core pre-dev docs for our 24-hour hackathon project: an AI triage dashboard for clinic nurses built with Next.js and FastAPI.
```

Example follow-up prompts:

- `Create docs/prd.md for our campus food-waste matcher.`
- `Based on our PRD, generate architecture.md and api-contract.md.`
- `Create a minimal 24-hour doc pack before we start coding.`
- `Update memory.md: auth and upload work now, OCR API rate-limits on large PDFs.`

### Validate a Generated Docs Folder

Run the included Python validator (standard library only, Python 3.9+):

```bash
python3 scripts/validate_docs.py /path/to/your-hackathon-project
```

Pass `--strict` to treat unfilled placeholders as errors:

```bash
python3 scripts/validate_docs.py /path/to/your-hackathon-project --strict
```

The validator checks for:

- Presence and non-empty status of core docs (`prd.md`, `phases.md`, `rules.md`, `memory.md`)
- Accidental secret/API key leaks in Markdown files and non-empty values in `.env.example`
- Leftover template placeholders (such as `[Project Name]`, `[TBD]`, `[Endpoint]`)

## Publish to GitHub

```bash
unzip Document-prepare-skill.zip
cd Document-prepare-skill
git init
git add .
git commit -m "Add Document-prepare-skill"
git branch -M main
git remote add origin https://github.com/<your-username>/Document-prepare-skill.git
git push -u origin main
```

## Key Design Decisions

- **Progressive disclosure:** Templates live in `references/` so `SKILL.md` stays compact (~190 lines) and low-token when triggered.
- **No fabricated progress:** Explicitly separates working, in-progress, and blocked features so demos and pitches stay honest.
- **AI coding agent friendly:** Includes structured context-loading rules in `memory.md` and `rules.md` to prevent drift during AI-assisted sprints.
- **Security by default:** Documents empty keys only in `.env.example` and flags leaked credentials with `validate_docs.py`.

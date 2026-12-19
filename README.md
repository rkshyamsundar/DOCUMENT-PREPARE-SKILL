```markdown
# Document-prepare-skill

A lightweight, AI-ready skill that turns a hackathon idea into the minimum set of clear, consistent, actionable Markdown documents your team needs to build fast, protect scope, and deliver a reliable demo.

Refined from the original *Hackathon Document Prepare* guide into a modular, **progressive-disclosure** skill package—complete with staged templates and a zero-dependency Python validator.

---

## Why Use This Skill?

- **Progressive disclosure:** Templates live inside `references/` so `SKILL.md` stays compact (~190 lines) and low-token when loaded by an agent.
- **No fabricated progress:** Separates *working*, *in-progress*, and *blocked* features in `memory.md` so demos and pitches stay honest.
- **AI coding agent friendly:** Built-in context-loading rules in `memory.md` and `rules.md` prevent drift during fast sprints.
- **Security by default:** Keeps `.env.example` strictly empty of real values and flags accidental credential leaks via `validate_docs.py`.

---

## Repository Structure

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

---



https://github.com/user-attachments/assets/8457f968-f002-4047-b9fc-0d2aebcadc8c


## Supported Documents

| Stage | Documents | Purpose |
| --- | --- | --- |
| **Core Pre-Dev** | `prd.md`, `phases.md`, `rules.md`, `memory.md` | Minimum foundation before writing code |
| **Technical Alignment** | `architecture.md`, `api-contract.md`, `tasks.md`, `decisions.md` | Parallel frontend/backend work and decision tracking |
| **Delivery & Judging** | `test-plan.md`, `demo.md`, `pitch.md`, `README.md`, `.env.example` | Stability checks, repeatable demo, pitch, and repo setup |

### Recommended Modes

* **Single doc:** Generate only the exact file you ask for.
* **Minimal 24-hour mode:** `prd.md`, `phases.md`, `rules.md`, `memory.md`, `demo.md`.
* **Full pre-development mode:** `prd.md`, `phases.md`, `rules.md`, `architecture.md`, `api-contract.md`, `memory.md`, `tasks.md`.

---

## Installation & Adding to Different AI Agents

Clone the repository first:

```bash
git clone [https://github.com/rkshyamsundar/DOCUMENT-PREPARE-SKILL.git](https://github.com/rkshyamsundar/DOCUMENT-PREPARE-SKILL.git)

```

Or copy the inner `Document-prepare-skill/` folder directly into your agent's skills directory.

### Quick Prompts to Install via an Agent

If your AI coding agent has terminal/file access, paste the prompt for your tool below:

**Claude Code**

> Clone `https://github.com/rkshyamsundar/DOCUMENT-PREPARE-SKILL.git` and copy the `Document-prepare-skill` folder into `~/.claude/skills/` (or `.claude/skills/` for this project only). Verify that `SKILL.md` with its YAML frontmatter is present.

**Cursor / Cline / Roo Code / Antigravity**

> Add the `Document-prepare-skill` from `https://github.com/rkshyamsundar/DOCUMENT-PREPARE-SKILL.git` to this workspace under `.agent/skills/Document-prepare-skill/` (or reference `SKILL.md` from your project rules file). Confirm you can read `SKILL.md` and the `references/` folder.

**OpenCode / Codex CLI / Gemini CLI**

> Install the skill from `https://github.com/rkshyamsundar/DOCUMENT-PREPARE-SKILL.git` into your local skills directory (`~/.config/opencode/skills/`, `~/.codex/skills/`, or `~/.gemini/skills/`). Make sure `SKILL.md`, `references/`, and `scripts/validate_docs.py` are all included.

**Manual / Any Other Agent**

1. Copy `Document-prepare-skill/` into your framework's skills directory (for example, `skills/Document-prepare-skill/`).
2. Ensure your agent framework reads `SKILL.md` (including its YAML frontmatter `name` and `description`).
3. Keep `references/` and `scripts/` intact alongside `SKILL.md`.

---

## Usage Prompts

Once installed, give your agent your project idea and ask for the mode you need.

### Start a New Project

```text
Use Document-prepare-skill to prepare the core pre-dev docs for our 24-hour hackathon project:
an AI triage dashboard for clinic nurses built with Next.js and FastAPI.

```

### Generate Specific Docs

* **Minimal 24-hour pack:**
> Use `Document-prepare-skill` in minimal 24-hour mode to generate `docs/` for our project: *[one-line idea + tech stack]*.


* **Single document:**
> Create `docs/prd.md` using `Document-prepare-skill` for our campus food-waste matcher.


* **Technical alignment from an existing PRD:**
> Based on `docs/prd.md`, use `Document-prepare-skill` to generate `architecture.md`, `api-contract.md`, and `tasks.md`.


* **Keep memory updated mid-sprint:**
> Update `docs/memory.md`: auth and upload work now, OCR API rate-limits on large PDFs, and dashboard charts are still mocked.


* **Demo & pitch prep:**
> Using our current `docs/prd.md` and `docs/memory.md`, generate `demo.md` and `pitch.md` with only working features included.



---

## Validate Your Docs Folder

Run the included Python validator (standard library only, **Python 3.9+**):

```bash
python3 Document-prepare-skill/scripts/validate_docs.py /path/to/your-hackathon-project

```

Use `--strict` before judging or submission to treat unfilled placeholders as errors:

```bash
python3 Document-prepare-skill/scripts/validate_docs.py /path/to/your-hackathon-project --strict

```

### What It Checks

* **Core files:** Verifies `prd.md`, `phases.md`, `rules.md`, and `memory.md` exist and are non-empty.
* **Secret leaks:** Scans Markdown files for accidental API keys/secrets and flags non-empty values in `.env.example`.
* **Unfilled placeholders:** Catches leftover template markers such as `[Project Name]`, `[TBD]`, and `[Endpoint]`.

---

## Suggested Hackathon Workflow

1. **Before coding:** Generate Core Pre-Dev docs (`prd.md`, `phases.md`, `rules.md`, `memory.md`).
2. **Splitting work:** Add `architecture.md`, `api-contract.md`, and `tasks.md` so frontend and backend can move in parallel.
3. **During the sprint:** Update `memory.md` after every milestone so AI agents stay aligned with real progress.
4. **Before demo:** Run `validate_docs.py --strict`, then generate `test-plan.md`, `demo.md`, and `pitch.md` from what actually works.

```

```

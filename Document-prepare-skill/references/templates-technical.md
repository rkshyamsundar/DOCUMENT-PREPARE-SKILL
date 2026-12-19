# Technical Documentation Templates

Reference templates for technical coordination and implementation: `architecture.md`, `api-contract.md`, `tasks.md`, and `decisions.md`.

---

## 5. `docs/architecture.md` (System Design)

Defines how major components connect so developers can integrate cleanly.

**Triggers:** "Create architecture", "Create architecture.md", "technical architecture", "plan system design".

```md
# Architecture - [Project Name]

## System Overview

```text
USER
  -> FRONTEND
  -> BACKEND / API
  -> CORE PROCESSING
  -> DATABASE / AI / EXTERNAL APIs
  -> RESULT
```

## Components

| Component | Responsibility | Stack | Owner |
| --- | --- | --- | --- |
| Frontend | [UI and state] | [Tech] | [Name] |
| Backend | [API and orchestration] | [Tech] | [Name] |
| Data / Storage | [Persistence] | [Tech] | [Name] |
| AI / External | [Inference / API] | [Tech] | [Name] |

## External APIs

| API | Purpose | Fallback |
| --- | --- | --- |
| [Service] | [Why used] | [Cached / mock / degraded mode] |

## Data Flow

1. User [triggers action].
2. Frontend sends [request] to [endpoint].
3. Backend validates and processes [payload].
4. Data / AI layer returns [output].
5. Backend returns normalized response.
6. Frontend renders [result or error state].

## Key Technical Decisions

- [Decision 1 and concise rationale]
- [Decision 2 and concise rationale]

## Constraints

- [Rate limits, latency caps, hackathon infra limits]

## Fallback Strategy

[How the app keeps working if external APIs, AI models, or the network fail.]
```

---

## 6. `docs/api-contract.md` (Frontend-Backend Contract)

Enables parallel frontend and backend development without integration surprises.

**Triggers:** "Create API contract", "Create api-contract.md", "define API", "frontend backend contract".

```md
# API Contract - [Project Name]

**Base URL:** `[http://localhost:8000/api]` (or deployed URL)

## [METHOD] /api/[endpoint]

**Purpose:** [What this endpoint does.]

### Request Body

```json
{
  "field": "value"
}
```

### Validation Rules

- `field`: required, [type / constraint].

### Success Response (`200 OK`)

```json
{
  "result": "value"
}
```

### Error Responses

| Status | Meaning | Example Payload |
| --- | --- | --- |
| `400` | Invalid input | `{"error": "Missing required field"}` |
| `500` | Server or upstream failure | `{"error": "Processing failed, please retry"}` |

### Frontend Behavior

- **Loading:** [Spinner / skeleton / disabled button]
- **Success:** [Exact UI transition]
- **Error:** [User-friendly message and retry option]

### Fallback

[What happens if an external dependency times out or fails.]
```

---

## 7. `docs/tasks.md` (Actionable Task Breakdown)

Breaks the MVP into small, single-owner, testable tasks with explicit dependencies.

**Triggers:** "Create tasks", "Create tasks.md", "break down the project", "development tasks".

```md
# Tasks - [Project Name]

**Rule:** One owner per task. Keep each task under 2 hours; split if larger.

## Must-Have

- [ ] T-01 - [Task description] | Owner: [Name] | Depends on: None
- [ ] T-02 - [Task description] | Owner: [Name] | Depends on: T-01

## Nice-to-Have

- [ ] T-03 - [Task description] | Owner: [Name] | Depends on: T-02

## Blocked

- [ ] T-04 - [Task description] | Owner: [Name] | Blocker: [Exact issue]

## Done

- [x] T-00 - [Completed task] | Owner: [Name]
```

---

## 8. `docs/decisions.md` (Architecture & Scope Decision Log)

Preserves key trade-offs so the team stops re-debating settled choices.

**Triggers:** "Create decision log", "Create decisions.md", "record project decisions".

```md
# Decision Log - [Project Name]

## D-001 - [Decision Name]

**Date:** [Date/Time]
**Owner:** [Name]

- **Decision:** [What was chosen]
- **Reason:** [Why this beat alternatives]
- **Consequence:** [Trade-off or constraint accepted]

## D-002 - [Decision Name]

**Date:** [Date/Time]
**Owner:** [Name]

- **Decision:** [What was chosen]
- **Reason:** [Why this beat alternatives]
- **Consequence:** [Trade-off or constraint accepted]
```

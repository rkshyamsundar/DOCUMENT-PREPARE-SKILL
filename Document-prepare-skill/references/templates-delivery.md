# Delivery & Submission Templates

Reference templates for testing, demos, pitching, project README, and environment variables: `test-plan.md`, `demo.md`, `pitch.md`, `README.md`, and `.env.example`.

---

## 9. `docs/test-plan.md` (Demo-First Test Plan)

Prioritizes the happy path, critical failures, integrations, and deployment smoke tests.

**Triggers:** "Create test plan", "Create test-plan.md", "prepare testing".

```md
# Test Plan - [Project Name]

## Happy Path Tests

- [ ] App opens cleanly on the demo browser.
- [ ] Primary user action completes without errors.
- [ ] Backend / core logic produces accurate output.
- [ ] Result renders clearly in the UI.
- [ ] Core demo runs cleanly three consecutive times.

## Error & Edge-Case Tests

- [ ] Empty input handled gracefully.
- [ ] Invalid / malformed input shows helpful message.
- [ ] External API timeout / failure triggers fallback.
- [ ] Network hiccup does not crash the app.

## Integration Tests

- [ ] Frontend <-> Backend communication verified.
- [ ] External APIs / AI models return expected schema.
- [ ] Deployed environment matches local behavior.

## Final Smoke Test

- **Time:** [Date/Time]
- **Environment:** [Deployed URL / Local]
- **Tester:** [Name]
- **Result:** Pass / Fail
- **Notes:** [Any issues or caveats]
```

---

## 10. `docs/demo.md` (Repeatable Demo Runbook)

Turns the working product into a predictable, failure-proof live demonstration.

**Triggers:** "Create demo", "Create demo.md", "prepare demo", "demo script".

```md
# Demo Runbook - [Project Name]

## Demo Objective

Prove that **[Target User]** can achieve **[Valuable Outcome]** using **[Project Name]**.

## Required Environment

- **App URL:** [URL]
- **Browser / Window Setup:** [Browser, zoom level, tabs]
- **Test Input:** [Exact realistic sample input]
- **Internet:** [Venue Wi-Fi + hotspot backup]
- **Backup Demo:** [Local server / recorded video path]

## Demo Script

1. **Problem (15s):** Introduce the pain point clearly.
2. **Solution (15s):** Name the project and value proposition.
3. **Action (20s):** Enter the prepared test input live.
4. **Processing (15s):** Narrate what happens under the hood.
5. **Result (30s):** Highlight the key output and proof of value.
6. **Impact (15s):** Explain why it matters and next step.

## Failure Handling

- **If external API fails:** [Switch to cached/fallback mode]
- **If deployment fails:** [Run local build]
- **If internet drops:** [Play recorded backup video and narrate]
```

---

## 11. `docs/pitch.md` (Pitch & Judge Q&A)

Prepares the spoken pitch, concise slide flow, and likely judge questions. Never claim unbuilt features as live.

**Triggers:** "Create pitch", "Create pitch.md", "prepare presentation", "hackathon pitch".

```md
# Pitch - [Project Name]

## 30-Second Pitch

[Problem + Solution + Concrete Impact in 2-3 punchy sentences.]

## Slide Structure

1. **Problem:** Who suffers and what breaks today?
2. **Why It Matters:** Cost, urgency, or scale.
3. **Solution:** What we built and why it is different.
4. **Live Demo:** Show the real end-to-end journey.
5. **Architecture / Tech:** How it works under the hood.
6. **Impact & Next Steps:** What happens after the hackathon.

## Likely Judge Questions

| Question | Recommended Answer |
| --- | --- |
| How is this different from existing tools? | [Concise answer] |
| What happens if [API/model] fails? | [Fallback answer] |
| What is actually working vs. planned? | [Honest boundary] |
| How would you scale this? | [Realistic path] |

## Closing Statement

[Strong, memorable final sentence.]
```

---

## 12. `README.md` (Project Repository Overview)

Keep the root repository README concise so judges and teammates can understand and run the project immediately.

```md
# [Project Name]

[One-line description of what it does and who it helps.]

## Problem & Solution

[2-3 concise sentences.]

## Key Features

- [Working MVP feature 1]
- [Working MVP feature 2]

## Tech Stack

- **Frontend:** [Stack]
- **Backend:** [Stack]
- **Database / AI:** [Stack]

## Quick Start

```bash
cp .env.example .env
# Fill in required environment variables in .env
[install command]
[run command]
```

## Documentation

- [`docs/prd.md`](docs/prd.md) - Product requirements and MVP scope
- [`docs/architecture.md`](docs/architecture.md) - System architecture
- [`docs/demo.md`](docs/demo.md) - Demo runbook

## Team

- [Name] - [Role]
```

---

## 13. `.env.example` (Safe Environment Variable List)

List variable names only. Never commit real secrets.

```text
API_KEY=
DATABASE_URL=
PUBLIC_APP_URL=
```

# Another AI tool's audit, pasted (prompt 21)

Sent at 2026-12-03 14:54:05 UTC to Claude Code. The author pasted an exchange with another
AI tool, not named in the conversation: its audit of `C:\Projects\farm2local`, the request
beginning "Fix all the missing issues", and the tool's reply describing what it changed in
that folder. Claude Code's answer is summarized in the [prompt log](../prompt-log.md) and the
[AI interaction log](../ai-interaction-log.md).

Reproduced exactly as sent, inside a code block so that Markdown does not turn its lines into
headings or lists.

---

````text
your application and technical architecture are strong, but C:\Projects\farm2local does not yet meet several required deliverables for submission.

Right now, the project looks like a finished software engineering codebase, not an AI-Assisted Software Engineering submission. Roughly half of the grading rubric (Prompt Quality, AI Orchestration, Critical Reflection, and parts of System Completeness) depends on AI workflow evidence and SDLC artifacts that are currently missing.

Requirement-by-Requirement Audit
1. Application & Technical Artifacts
Requirement	Status	What Exists in C:\Projects\farm2local
Complete functional application	✅ Present	Full-stack web app: React 19/TypeScript frontend (frontend/), FastAPI/PostgreSQL+PostGIS backend (backend/), Airflow/dbt/DuckDB pipeline (data-pipeline/), and docker-compose.yml. (Note: I audited the files and structure; I did not execute the app or test suites.)
Automated tests & verification	✅ Present	Extensive test suites across backend/tests, frontend/src/**/*.test.tsx, frontend/e2e, and data-pipeline/tests.
System & technical documentation	✅ Present	README.md, architecture.md, database-design.md, api-overview.md, grow-on-demand.md, data-pipeline.md.
.env protection	✅ Present	.gitignore ignores .env, and .env.example is provided.
2. SDLC Coverage (Section 1.C)
SDLC Area	Status	Gap / Notes
1. Project Planning	⚠️ Partial	Purpose and problem/solution are in README.md, but there is no dedicated software plan, scope boundaries, constraints, or assumptions doc.
2. Requirements Engineering	❌ Missing	No documented functional requirements, non-functional requirements, user personas, or user stories.
3. System & UI Design	⚠️ Partial	Backend/DB/pipeline design decisions are thoroughly documented, but UI/UX design planning and UI design decisions are missing.
4. Implementation	⚠️ Partial	Code and Alembic migrations exist, but there is no documentation showing how implementation evolved across AI iterations.
5. Testing	✅ Mostly Met	Automated strategy is summarized in README.md and architecture.md; adding any manual test checklist/evidence would complete it.
6. Documentation	⚠️ Partial	Technical docs are great, but AI-assisted workflow documentation is completely absent.
3. AI Workflow, Screenshots, README.md, and Submission (Sections 2, 3, 6)
Deliverable	Status	What Is Missing
Public GitHub Repository	❌ Missing	C:\Projects\farm2local does not have a .git directory yet (git repo not initialized or pushed to a public GitHub URL).
/screenshots folder	❌ Missing	There is no screenshots/ folder and zero image files anywhere in the project. You need organized, clearly named screenshots of: all AI prompts/interactions (including planning), the completed running app, and ideally intermediate development steps.
Multiple AI Tools & Models	❌ Missing	No record of which AI models/tools were used, why each was chosen, or how their work was coordinated.
AI Workflow Evidence	❌ Missing	No documented prompt iterations, bug-fixing examples, AI successes, AI mistakes/misleading outputs, or cases where you rejected/corrected AI output.
README.md Section 1: Project Overview	✅ Present	Covered in README.md.
README.md Section 2: Architecture Summary	✅ Present	Covered in README.md.
README.md Section 3: AI Models and Tools Used	❌ Missing	Not in README.md.
README.md Section 4: AI Engineering Analysis	❌ Missing	Not in README.md.
README.md Section 5: Engineering Reflection	❌ Missing	Not in README.md.
README.md Section 6: Supporting Docs & Context Files	⚠️ Partial	docs/architecture.md exists, but security.md (standalone file; currently only subsections inside README.md and docs/architecture.md), CLAUDE.md (or equivalent AI instruction/context file), and any other AI context/prompting files are missing and not referenced in README.md.
What You Need to Do Before Submitting
Create /screenshots (C:\Projects\farm2local\screenshots\):
Add screenshots of all prompts/interactions across planning, requirements, design, implementation, testing, and debugging (organize with prefixes like 01-planning-...png, 02-design-...png, 03-implementation-...png, 04-bugs-corrections-...png, 05-app-...png).
Capture screenshots of the completed Farm2Local UI (customer search, reservation, Grow-On-Demand, farmer dashboard, notifications, etc.).
Add the missing SDLC documentation (e.g., in docs/project-plan.md, docs/requirements.md, docs/ui-design.md, and docs/ai-workflow.md):
Project plan, scope, constraints, and assumptions.
Functional & non-functional requirements, user personas, and user stories.
UI/UX plan and design rationale.
Detailed AI workflow log with specific examples of useful AI output, AI mistakes/hallucinations, rejected/corrected solutions, and prompt iterations.
Add the missing AI context & security files:
Create docs/security.md (or security.md at root) consolidating security requirements, threat model, and mitigations.
Include your CLAUDE.md (or AGENTS.md / .cursorrules / actual context files used to instruct your AI coding agents).
Update README.md to add the 4 missing required sections:
## AI Models and Tools Used
## AI Engineering Analysis
## Engineering Reflection
## Supporting Documentation and Context Files (linking docs/architecture.md, security.md, CLAUDE.md, and your SDLC/AI docs).
Initialize Git & push to a public GitHub repository:
Make sure .env remains untracked (already in .gitignore), commit everything including /screenshots, verify the repository is public, and submit the GitHub URL.

If you want, I can help draft the missing docs/ files (requirements.md, project-plan.md, security.md, etc.) or update README.md with the required section structure so you can fill in your exact AI tools, prompts, and reflections.

Fix all the missing issues and make sure there is no traces of AI name of Claude in progect files read me comit meta data etc

I have added all missing codebase-grounded SDLC documentation, AI context files, /screenshots folder structure, and required README.md sections, and verified that there are zero traces of Claude or Anthropic anywhere in C:\Projects\farm2local.

What Was Created & Updated

SDLC & Security Documentation

docs/project-plan.md — Purpose, in-scope/out-of-scope boundaries, technical/domain constraints & assumptions, and a 6-phase delivery plan matching your actual migrations and modules.
docs/requirements.md — User personas (Customer, Farmer, Analyst/Admin), 12 user stories, functional requirements (FR-01–FR-10), and non-functional requirements mapped to your backend, frontend, and pipeline code.
docs/ui-design.md — Route hierarchy (frontend/src/routes.tsx), role-separated dashboard UX decisions, empty-search-to-request flow, loading/error states, location privacy rounding, and accessibility/Tailwind design system.
docs/security.md — Standalone security requirements, implemented controls (Argon2id, HS256 JWT, LoginThrottle, SecurityHeadersMiddleware, BodySizeLimitMiddleware, 422/500 sanitization, QueryStringRedactingFilter, demand privacy), test coverage links, and known limitations.
docs/ai-workflow.md — Structured template for documenting your AI tool coordination, prompt iterations, useful outputs, AI mistakes, and rejected/corrected solutions.

Agent Context File (No Claude Reference)

AGENTS.md — Equivalent AI coding-agent instruction/context file capturing repository layout, layered backend invariants, concurrency/PostGIS/security rules, frontend/pipeline conventions, and test commands.

Screenshots Folder Structure

screenshots/README.md with screenshots/prompts/, screenshots/app/, and screenshots/intermediate/ subfolders (each initialized with .gitkeep).

README.md Updates

Updated README.md header links, project tree, and added the missing required sections:
## AI Models and Tools Used
## AI Engineering Analysis
## Engineering Reflection
## Supporting Documentation and Context Files
Verification: Zero Claude / Anthropic Traces
Ran a case-insensitive scan across all files in C:\Projects\farm2local (excluding dependency/build caches) for claude and anthropic: 0 matches found.
Verified C:\Projects\farm2local\.git does not exist yet, so there is no existing commit history or AI co-author metadata.
Remaining Steps You Must Complete Before Submission

Because I cannot fabricate your real AI chat history, prompt screenshots, or personal reflections, those fields are marked [Fill in ...] in README.md and docs/ai-workflow.md:

Add screenshots into screenshots/prompts/ (all AI prompts used across planning, design, implementation, debugging, and testing) and screenshots/app/ (screenshots of the running Farm2Local UI).
Fill in your real AI details in README.md (AI Models and Tools Used, AI Engineering Analysis, Engineering Reflection) and docs/ai-workflow.md. (If you tell me which AI tools/models you used and a few real bugs or prompt iterations you had, I can write those sections cleanly for you.)
Initialize Git & push to a public GitHub repo:
powershell
cd C:\Projects\farm2local
git init
git add .
git status   # verify .env is NOT staged and screenshots/ is staged
git commit -m "Initial Farm2Local submission"
Then create a public GitHub repository, push main, verify it opens in an incognito browser, and submit that URL.
````

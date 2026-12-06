# Screenshots and Evidence Index

Every screenshot the course brief requires, where it goes, and what it is evidence of. A row
is marked **Captured** only once the image file is in this folder.

| Folder | Contents |
| ------ | -------- |
| [`planning/`](planning/) | Prompts and responses from planning: the master specification and the assignment's audit and scope decisions |
| [`ai-interactions/`](ai-interactions/) | Every other prompt and response, including the second model's review |
| [`application/`](application/) | The finished application's screens |
| [`development/`](development/) | Optional: intermediate states, failing tests, before-and-after views |

**Naming.** `NN-short-description.png`, numbered in the order things happened. A long
conversation turn split over several images gets a letter: `01a-…`, `01b-…`. A turn that
needs more images than there are letters gets its own folder, numbered in order, like
`planning/01-master-specification/`.

**Capturing a prompt.** On Windows, press Win+Shift+S and select the conversation. Include
the prompt and enough of the response to show what came back. For long responses, capture
the start and the final summary.

## Planning

| File | Shows | Related | Status |
| ---- | ----- | ------- | ------ |
| [`planning/01-master-specification/`](planning/01-master-specification/), [`01.png`](planning/01-master-specification/01.png) to [`44.png`](planning/01-master-specification/44.png) | The master specification sent as the project's first prompt, from its title to its last line, `Start Phase 1`, in the order of the text. The author's screen captures, cropped to the conversation: 01, 02, 04, 06 to 08, 11, 12, 14, 16 and 19 taken on 2026-12-04, the rest on 2026-12-05. Each image overlaps the next except in five places, where a few lines fall between them: the search endpoint and its first parameter (21 and 22), the reservation statuses after `PENDING` and the reservation rules (23 and 24), `Reserve Farm Experience` (24 and 25), `Project Structure` in the README list (36 and 37), and Steps 4 to 6 of the daily protocol with the lines either side (38 and 39). The specification file has the full text | [Prompt 1](../docs/ai/prompt-log.md), [the specification](../docs/ai/master-specification.md) | Captured |
| [`ai-interactions/01a-phase-01-foundation.png`](ai-interactions/01a-phase-01-foundation.png), top half | The agent's reply to the specification: `Spec received`, a read-only check of the machine, and the wait for `Start Phase 1` | Prompt 1 | Captured |
| `planning/02-assignment-kickoff-v1-interrupted.png` | The first version of the assignment prompt, stopped by the author | Prompt 16, [version 1](../docs/ai/prompts/2026-11-11-assignment-kickoff-v1-interrupted.md) | Not captured |
| `planning/03-assignment-kickoff-v2-brief-missing.png` | The rewritten prompt, and the agent asking for the missing brief | Prompt 17, [version 2](../docs/ai/prompts/2026-11-12-assignment-kickoff-v2.md) | Not captured |
| `planning/04-assignment-brief-and-audit.png` | The pasted brief and the audit with two improvement options | Prompt 18, [audit](../docs/assignment-audit.md) | Not captured |

## AI interactions

The Claude Code images (`01a`–`11g`, `13`, `23a`–`23h`) are the author's screen captures of
the Claude Code app taken on 2026-12-05, cropped to the conversation pane (`1215x1140`) and
organized by prompt/phase without altering conversation content.

| File | Shows | Related | Status |
| ---- | ----- | ------- | ------ |
| [`ai-interactions/01a-…`](ai-interactions/01a-phase-01-foundation.png) to [`01f-phase-01-foundation.png`](ai-interactions/01f-phase-01-foundation.png) | `Start Phase 1`, the progress notes, and the whole phase report | Prompt 2 | Captured (6 images) |
| [`ai-interactions/02a-…`](ai-interactions/02a-phase-02-authentication.png) to [`02f-phase-02-authentication.png`](ai-interactions/02f-phase-02-authentication.png) | `start Phase 2`, the progress notes, and the whole phase report; `Start Phase 3` at the bottom of `02f` | Prompt 3 | Captured (6 images) |
| [`ai-interactions/03a-…`](ai-interactions/03a-phase-03-farms.png) to [`03f-phase-03-farms.png`](ai-interactions/03f-phase-03-farms.png) | `Start Phase 3`, the progress notes, and the whole Phase 3 completion report | Prompt 4 | Captured (6 images) |
| [`ai-interactions/04a-…`](ai-interactions/04a-phase-04-products-search.png) to [`04e-phase-04-products-search.png`](ai-interactions/04e-phase-04-products-search.png) | `Phase 4` progress notes, PostGIS radius search, and the Phase 4 report | Prompt 5 | Captured (5 images) |
| [`ai-interactions/05a-…`](ai-interactions/05a-phase-05-reservations.png) to [`05g-phase-05-reservations.png`](ai-interactions/05g-phase-05-reservations.png) | `Start Phase 5` progress notes, concurrency tests, and the Phase 5 report | Prompt 6 | Captured (7 images) |
| [`ai-interactions/06a-…`](ai-interactions/06a-phase-06-grow-on-demand.png) to [`06g-phase-06-grow-on-demand.png`](ai-interactions/06g-phase-06-grow-on-demand.png) | Phase 6 Grow-On-Demand implementation and completion report; `start phase 7` at bottom of `06g` | Prompt 7 | Captured (7 images) |
| [`ai-interactions/07a-…`](ai-interactions/07a-phase-07-journey-notifications.png) to [`07f-phase-07-journey-notifications.png`](ai-interactions/07f-phase-07-journey-notifications.png) | Phase 7 polls, crop journey, notifications, and completion report; `Start Phase 8` at bottom of `07f` | Prompt 8 | Captured (6 images) |
| [`ai-interactions/08a-…`](ai-interactions/08a-phase-08-security-testing.png) to [`08i-phase-08-security-testing.png`](ai-interactions/08i-phase-08-security-testing.png) | Phase 8 security review, Playwright E2E tests, and completion report; `Start phase 9` at bottom of `08i` | Prompt 9 | Captured (9 images) |
| [`ai-interactions/09a-…`](ai-interactions/09a-phase-09-pipeline-docker-down.png) to [`09h-phase-09-pipeline-docker-down.png`](ai-interactions/09h-phase-09-pipeline-docker-down.png) | Phase 9 analytics pipeline written while Docker Desktop was down, stopping without claiming completion | Prompt 10, [interaction log](../docs/ai/ai-interaction-log.md) | Captured (8 images) |
| [`ai-interactions/10a-…`](ai-interactions/10a-fix-all-the-bugs.png) to [`10f-fix-all-the-bugs.png`](ai-interactions/10f-fix-all-the-bugs.png) | `fix all the bugs`, Docker restarted, Airflow timetable & `DagBag` fixes, and verified test results | Prompt 11, interaction log | Captured (6 images) |
| [`ai-interactions/11a-…`](ai-interactions/11a-phase-10-release-candidate.png) to [`11g-phase-10-release-candidate.png`](ai-interactions/11g-phase-10-release-candidate.png) | `phase 10` release candidate checks, secrets scan, docs, and final validation report | Prompt 12 | Captured (7 images) |
| `ai-interactions/12-next-phase-declined.png` | `next phase` and the agent declining to invent one | Prompt 13 | Not captured |
| [`ai-interactions/13-summarize.png`](ai-interactions/13-summarize.png) | `summarize this` | Prompt 14 | Captured (1 image) |
| `ai-interactions/14-final-project-link.png` | `give final project link` | Prompt 15 | Not captured |
| `ai-interactions/15-second-model-scope-review.png` | The second model's review of the two improvement options (optional now that the choice is made) | [Scope review prompt](../docs/ai/second-model-review-prompt.md) | Not run |
| `ai-interactions/16-option-a-decision.png` | The author's `Go with Option A` | Prompt 19, [implementation log](../docs/implementation-log.md) | Not captured |
| `ai-interactions/17-docker-approval-question.png` | The agent asking before repairing Docker, and the author's answer | Prompt 19, [interaction log](../docs/ai/ai-interaction-log.md) | Not captured |
| `ai-interactions/18-implementation-and-results.png` | The agent's report: iterations, test results, defects found | Prompt 19, [testing](../docs/testing.md) | Not captured |
| `ai-interactions/19-where-is-the-project.png` | `where is this entire project saved in local` and the answer naming this folder | Prompt 20 | Not captured |
| `ai-interactions/20-other-ai-audit-claude-removal-declined.png` | The other tool's audit of the old copy, pasted, and the agent declining to remove Claude from the documentation | Prompt 21, [the prompt](../docs/ai/prompts/2026-12-03-other-ai-audit-pasted.md), [interaction log](../docs/ai/ai-interaction-log.md) | Not captured |
| `ai-interactions/antigravity/` (A3, A4) | Antigravity (`Gemini 4 Hydrogen`) auditing `C:\Users\laksh\agriculture` and running the code review (full text archived in the review files) | Prompt 22 (A3 and A4), [code review prompt](../docs/ai/second-model-code-review-prompt.md), [review response](../docs/ai/second-model-code-review-response.md) | Not in repository |
| `ai-interactions/22a-review-follow-up-docker-approval.png` | The review follow-up prompt, and the agent asking before repairing Docker | Prompt 23, [the prompt](../docs/ai/prompts/2026-12-03-review-follow-up.md) | Not captured |
| `ai-interactions/22b-review-follow-up-results.png` | The agent's final report: commands, results, decisions on the review's follow-ups | Prompt 23, [implementation log](../docs/implementation-log.md), [testing](../docs/testing.md) | Not captured |
| [`ai-interactions/23a-…`](ai-interactions/23a-final-checks-and-screenshot-guide.png) to [`23h-final-checks-and-screenshot-guide.png`](ai-interactions/23h-final-checks-and-screenshot-guide.png) | The final-checks prompt, personal-path table, link check (`164` links, `0` broken), brief audit, and screenshot capture guide | Prompt 24, [the prompt](../docs/ai/prompts/2026-12-04-final-checks-and-screenshot-guide.md) | Captured (8 images) |
| `ai-interactions/24-screenshot-request-backdating-found.png` | `can you give me the screenshots?`, and the agent stopping at the backdating request in Antigravity | Prompt 25 | Not captured |
| `ai-interactions/25-antigravity-captures-and-findings.png` | `whichever ones appropriate…`, and the report on the Antigravity captures and the backdated commits | Prompt 26 | Not captured |
| `ai-interactions/26-unclear-prompt.png` | `target products under 45` and the agent's question about it | Prompt 27 | Not captured |
| `ai-interactions/27-planning-screenshots-filed.png` | The request for screenshots of all prompts, and the first 11 specification images filed | Prompt 28 | Not captured |
| `ai-interactions/28-screenshot-watcher.png` | `add proper screenshot to the folder` and the watcher on the screenshots folder | Prompt 29 | Not captured |
| `ai-interactions/29-uploaded-question.png` | `is that uploaded in project folder` and the answer | Prompt 30 | Not captured |
| `ai-interactions/30-capture-request-and-filing.png` | `take screen shots from claude code for this project`, the agent declining, and the captures filed | Prompt 31 | Not captured |

### Antigravity

Antigravity prompts A1 to A7 and B1 to B13 are recorded in full in the
[prompt log](../docs/ai/prompt-log.md#antigravity-gemini-4-hydrogen) and summarized in the
[AI interaction log](../docs/ai/ai-interaction-log.md). Those 23 conversation images are not
present in `screenshots/ai-interactions/antigravity/` in the current repository.

## Application

Produced on 2026-11-12 by `npm run screenshots` (`frontend/e2e/capture-screenshots.ts`),
which drives the real application in Microsoft Edge with fresh data and saves each screen.
They show the final version, including the assignment improvement.

| File | Shows | Status |
| ---- | ----- | ------ |
| [`01-home.png`](application/01-home.png) | The home page | Captured |
| [`02-register.png`](application/02-register.png) | Registration with the role choice | Captured |
| [`03-farmer-dashboard-empty.png`](application/03-farmer-dashboard-empty.png) | A new farmer's empty state, offering to create a farm | Captured |
| [`04-farmer-farm-and-products.png`](application/04-farmer-farm-and-products.png) | Farm profile and products with stock controls | Captured |
| [`05-farmer-farm-events.png`](application/05-farmer-farm-events.png) | A farm event created | Captured |
| [`06-customer-product-search.png`](application/06-customer-product-search.png) | Search within 10 miles with results | Captured |
| [`07-customer-product-reserved.png`](application/07-customer-product-reserved.png) | A reservation confirmed in place | Captured |
| [`08-customer-farm-experiences.png`](application/08-customer-farm-experiences.png) | Nearby farm experiences | Captured |
| [`09-customer-empty-search-request-crop.png`](application/09-customer-empty-search-request-crop.png) | A search that finds nothing, offering a crop request | Captured |
| [`10-customer-crop-request-form.png`](application/10-customer-crop-request-form.png) | The request form, filled in from the search | Captured |
| [`11-customer-crop-request-sent.png`](application/11-customer-crop-request-sent.png) | The request sent and listed as Open | Captured |
| [`12-farmer-local-demand.png`](application/12-farmer-local-demand.png) | The farmer's local demand, totals only | Captured |
| [`13-farmer-grow-offer-form.png`](application/13-farmer-grow-offer-form.png) | A grow offer created from the demand | Captured |
| [`14-customer-offer-available-notification.png`](application/14-customer-offer-available-notification.png) | **The assignment improvement:** the customer told that their request was answered | Captured |
| [`15-customer-joined-grow-offer.png`](application/15-customer-joined-grow-offer.png) | The customer joined; the offer is confirmed | Captured |
| [`16-farmer-crop-update-posted.png`](application/16-farmer-crop-update-posted.png) | The farmer posts a crop update | Captured |
| [`17-customer-notifications.png`](application/17-customer-notifications.png) | All three notifications the customer received | Captured |
| [`18-customer-crop-journey.png`](application/18-customer-crop-journey.png) | The crop journey as the customer sees it | Captured |
| [`19-customer-reservations.png`](application/19-customer-reservations.png) | The customer's reservations | Captured |
| [`20-farmer-reservations.png`](application/20-farmer-reservations.png) | The farmer's reservations | Captured |

## Development (optional)

| File | Shows | Status |
| ---- | ----- | ------ |
| `development/01-fault-injection-tests-fail.png` | The conversation showing the new tests failing when the code was broken on purpose (6 and 2 failures), then passing | To capture from the conversation |
| `development/02-notifications-subtitle-defect.png` | The conversation showing the first screenshot with the outdated subtitle, before the fix | To capture from the conversation |
| `development/03-completed-offer-test-fails.png` | The conversation showing the new COMPLETED-offer test failing when `COMPLETED` is counted as active (1 failed, 13 passed), then passing | To capture from the conversation |

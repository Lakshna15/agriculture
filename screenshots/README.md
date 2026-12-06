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
| `planning/02-assignment-kickoff-v1-interrupted.png` | The first version of the assignment prompt, stopped by the author | Prompt 16, [version 1](../docs/ai/prompts/2026-11-11-assignment-kickoff-v1-interrupted.md) | To capture |
| `planning/03-assignment-kickoff-v2-brief-missing.png` | The rewritten prompt, and the agent asking for the missing brief | Prompt 17, [version 2](../docs/ai/prompts/2026-11-12-assignment-kickoff-v2.md) | To capture |
| `planning/04-assignment-brief-and-audit.png` | The pasted brief and the audit with two improvement options | Prompt 18, [audit](../docs/assignment-audit.md) | To capture |

## AI interactions

The Claude Code images are the author's screen captures of the Claude Code app, taken on
2026-12-05 and cropped to the conversation, with no other changes.

| File | Shows | Related | Status |
| ---- | ----- | ------- | ------ |
| [`ai-interactions/01a-…`](ai-interactions/01a-phase-01-foundation.png) to [`01f-phase-01-foundation.png`](ai-interactions/01f-phase-01-foundation.png) | `Start Phase 1`, the progress notes, and the whole phase report | Prompt 2 | Captured |
| [`ai-interactions/02a-…`](ai-interactions/02a-phase-02-authentication.png) to [`02f-phase-02-authentication.png`](ai-interactions/02f-phase-02-authentication.png) | `start Phase 2`, the progress notes, and the whole phase report; `Start Phase 3` at the bottom of `02f` | Prompt 3 | Captured |
| [`ai-interactions/03a-phase-03-farms.png`](ai-interactions/03a-phase-03-farms.png) | The Phase 3 progress notes, up to the heading of the phase report | Prompt 4 | Captured |
| `ai-interactions/03b-phase-03-farms.png` onward | The Phase 3 completion report | Prompt 4 | To capture |
| `ai-interactions/04-phase-04-products-search.png` | `Phase 4` and the phase report | Prompt 5 | To capture |
| `ai-interactions/05-phase-05-reservations.png` | `Start Phase 5` and the phase report | Prompt 6 | To capture |
| `ai-interactions/06-phase-06-grow-on-demand.png` | `Start Phase 6` and the phase report | Prompt 7 | To capture |
| `ai-interactions/07-phase-07-journey-notifications.png` | `start phase 7` and the phase report | Prompt 8 | To capture |
| `ai-interactions/08-phase-08-security-testing.png` | `Start Phase 8` and the security findings | Prompt 9 | To capture |
| `ai-interactions/09-phase-09-pipeline-docker-down.png` | `Start phase 9`, and the agent stopping because nothing could be tested | Prompt 10, [interaction log](../docs/ai/ai-interaction-log.md) | To capture |
| `ai-interactions/10-fix-all-the-bugs.png` | `fix all the bugs`, the Airflow schedule bug and the final results | Prompt 11, interaction log | To capture |
| `ai-interactions/11-phase-10-release-candidate.png` | `phase 10` and the final report | Prompt 12 | To capture |
| `ai-interactions/12-next-phase-declined.png` | `next phase` and the agent declining to invent one | Prompt 13 | To capture |
| `ai-interactions/13-summarize.png` | `summarize this` | Prompt 14 | To capture |
| `ai-interactions/14-final-project-link.png` | `give final project link` | Prompt 15 | To capture |
| `ai-interactions/15-second-model-scope-review.png` | The second model's review of the two improvement options (optional now that the choice is made) | [Scope review prompt](../docs/ai/second-model-review-prompt.md) | Not run |
| `ai-interactions/16-option-a-decision.png` | The author's `Go with Option A` | Prompt 19, [implementation log](../docs/implementation-log.md) | To capture |
| `ai-interactions/17-docker-approval-question.png` | The agent asking before repairing Docker, and the author's answer | Prompt 19, [interaction log](../docs/ai/ai-interaction-log.md) | To capture |
| `ai-interactions/18-implementation-and-results.png` | The agent's report: iterations, test results, defects found | Prompt 19, [testing](../docs/testing.md) | To capture |
| `ai-interactions/19-where-is-the-project.png` | `where is this entire project saved in local` and the answer naming this folder | Prompt 20 | To capture |
| `ai-interactions/20-other-ai-audit-claude-removal-declined.png` | The other tool's audit of the old copy, pasted, and the agent declining to remove Claude from the documentation | Prompt 21, [the prompt](../docs/ai/prompts/2026-12-03-other-ai-audit-pasted.md), [interaction log](../docs/ai/ai-interaction-log.md) | To capture |
| `ai-interactions/antigravity/03-…` and `04a-…` to `04d-…` | Antigravity (`Gemini 4 Hydrogen`) auditing `C:\Users\laksh\agriculture` and running the code review; listed with the other Antigravity captures [below](#antigravity) | Prompt 22 (A3 and A4), [code review prompt](../docs/ai/second-model-code-review-prompt.md), [review response](../docs/ai/second-model-code-review-response.md) | Captured |
| `ai-interactions/22a-review-follow-up-docker-approval.png` | The review follow-up prompt, and the agent asking before repairing Docker | Prompt 23, [the prompt](../docs/ai/prompts/2026-12-03-review-follow-up.md) | To capture |
| `ai-interactions/22b-review-follow-up-results.png` | The agent's final report: commands, results, decisions on the review's follow-ups | Prompt 23, [implementation log](../docs/implementation-log.md), [testing](../docs/testing.md) | To capture |
| `ai-interactions/23a-final-checks-prompt.png` | The final-checks prompt, sent after README section 5 was written | Prompt 24, [the prompt](../docs/ai/prompts/2026-12-04-final-checks-and-screenshot-guide.md) | To capture |
| `ai-interactions/23b-screenshot-guide-and-results.png` | The agent's report: the personal-path lines, the link and brief check, and the capture guide | Prompt 24 | To capture |
| `ai-interactions/24-screenshot-request-backdating-found.png` | `can you give me the screenshots?`, and the agent stopping at the backdating request in Antigravity | Prompt 25 | To capture |
| `ai-interactions/25-antigravity-captures-and-findings.png` | `whichever ones appropriate…`, and the report on the Antigravity captures and the backdated commits | Prompt 26 | To capture |
| `ai-interactions/26-unclear-prompt.png` | `target products under 45` and the agent's question about it | Prompt 27 | To capture |
| `ai-interactions/27-planning-screenshots-filed.png` | The request for screenshots of all prompts, and the first 11 specification images filed | Prompt 28 | To capture |
| `ai-interactions/28-screenshot-watcher.png` | `add proper screenshot to the folder` and the watcher on the screenshots folder | Prompt 29 | To capture |
| `ai-interactions/29-uploaded-question.png` | `is that uploaded in project folder` and the answer | Prompt 30 | To capture |
| `ai-interactions/30-capture-request-and-filing.png` | `take screen shots from claude code for this project`, the agent declining, and the captures filed | Prompt 31 | To capture |

### Antigravity

Every Antigravity prompt, A1 to A7 and B1 to B13 in the [prompt log](../docs/ai/prompt-log.md#antigravity-gemini-4-hydrogen).
Captured on 2026-12-04 (UTC) by Claude Code, with the author's permission, as screen captures
of the author's Antigravity app, each cropped to the conversation and saved as PNG without
other changes. On 2026-12-05 the 23 files were found missing from this folder; Claude Code
recreated them by the same conversion from the saved captures.

| File | Shows | Prompts | Status |
| ---- | ----- | ------- | ------ |
| [`01-brief-audit-of-old-copy.png`](ai-interactions/antigravity/01-brief-audit-of-old-copy.png) | The course brief pasted, and the audit of the old copy in `C:\Projects\farm2local` | A1 | Captured |
| [`02-remove-claude-traces-from-old-copy.png`](ai-interactions/antigravity/02-remove-claude-traces-from-old-copy.png) | The request to remove every trace of Claude, and the edits to the old copy | A2 | Captured |
| [`03-check-requirements.png`](ai-interactions/antigravity/03-check-requirements.png) | `use this and ceck for requirements` and the audit of this folder | A3 | Captured |
| [`04a-fix-all-requirements.png`](ai-interactions/antigravity/04a-fix-all-requirements.png) | `fix all requirements` and the start of the reply | A4 | Captured |
| [`04b-files-changed-by-review.png`](ai-interactions/antigravity/04b-files-changed-by-review.png) | The files Antigravity changed in this folder | A4 | Captured |
| [`04c-code-review-summary.png`](ai-interactions/antigravity/04c-code-review-summary.png) | The code review summary and its verdict | A4 | Captured |
| [`04d-steps-left-for-author.png`](ai-interactions/antigravity/04d-steps-left-for-author.png) | The steps left for the author, including section 5 "in your own words" | A4 | Captured |
| [`05-rate-this-project.png`](ai-interactions/antigravity/05-rate-this-project.png) | `rate this project` and the score | A5 | Captured |
| [`06-project-link-and-how-to-run.png`](ai-interactions/antigravity/06-project-link-and-how-to-run.png) | `give project link` and its answer, then `how to run this` | A6, A7 | Captured |
| [`07a-commit-and-backdate-request.png`](ai-interactions/antigravity/07a-commit-and-backdate-request.png) | The request to commit and backdate, and the first three commits with their dates | B1 | Captured |
| [`07b-backdated-commits-listed.png`](ai-interactions/antigravity/07b-backdated-commits-listed.png) | The fourth commit, and the push request | B1, B2 | Captured |
| [`08-push-backdated-commits.png`](ai-interactions/antigravity/08-push-backdated-commits.png) | The push to GitHub, and the brief pasted again | B2, B3 | Captured |
| [`09-drafts-review-follow-up-prompt.png`](ai-interactions/antigravity/09-drafts-review-follow-up-prompt.png) | Antigravity drafting the prompt sent as prompt 23 | B3 | Captured |
| [`10-checks-review-follow-up-report.png`](ai-interactions/antigravity/10-checks-review-follow-up-report.png) | Claude Code's report pasted, and Antigravity's check | B4 | Captured |
| [`11-commit-request-quota-error.png`](ai-interactions/antigravity/11-commit-request-quota-error.png) | The files still uncommitted, the commit request, and the quota error | B4, B5 | Captured |
| [`12-commit-f677d83-pushed.png`](ai-interactions/antigravity/12-commit-f677d83-pushed.png) | The request repeated, commit `f677d83` and its date, and the request for the reflection | B6, B7 | Captured |
| [`13-engineering-reflection-drafted.png`](ai-interactions/antigravity/13-engineering-reflection-drafted.png) | The request for the reflection and the start of Antigravity's draft | B7 | Captured |
| [`14-no-em-dashes.png`](ai-interactions/antigravity/14-no-em-dashes.png) | `no long em dashes anywhere please` and the redraft | B8 | Captured |
| [`15-section-5-written-into-readme.png`](ai-interactions/antigravity/15-section-5-written-into-readme.png) | The approval, and Antigravity writing the draft into README section 5 | B9 | Captured |
| [`16-drafts-final-checks-prompt.png`](ai-interactions/antigravity/16-drafts-final-checks-prompt.png) | Antigravity drafting the prompt sent as prompt 24 | B10 | Captured |
| [`17-declines-to-fake-screenshots.png`](ai-interactions/antigravity/17-declines-to-fake-screenshots.png) | The request for Claude Code to produce the screenshots, and Antigravity declining | B11 | Captured |
| [`18-author-will-capture-screenshots.png`](ai-interactions/antigravity/18-author-will-capture-screenshots.png) | The author deciding to capture the screenshots | B12 | Captured |
| [`19-checks-final-checks-report.png`](ai-interactions/antigravity/19-checks-final-checks-report.png) | Claude Code's report on prompt 24 pasted, and Antigravity's check | B13 | Captured |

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

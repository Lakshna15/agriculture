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
conversation turn split over several images gets a letter: `01a-…`, `01b-…`.

**Capturing a prompt.** On Windows, press Win+Shift+S and select the conversation. Include
the prompt and enough of the response to show what came back. For long responses, capture
the start and the final summary.

## Planning

| File | Shows | Related | Status |
| ---- | ----- | ------- | ------ |
| `planning/01-master-specification-prompt.png` | The master specification sent as the project's first prompt, and the agent's reply | [Prompt 1](../docs/ai/prompt-log.md), [the specification](../docs/ai/master-specification.md) | To capture |
| `planning/02-assignment-kickoff-v1-interrupted.png` | The first version of the assignment prompt, stopped by the author | Prompt 16, [version 1](../docs/ai/prompts/2026-11-11-assignment-kickoff-v1-interrupted.md) | To capture |
| `planning/03-assignment-kickoff-v2-brief-missing.png` | The rewritten prompt, and the agent asking for the missing brief | Prompt 17, [version 2](../docs/ai/prompts/2026-11-12-assignment-kickoff-v2.md) | To capture |
| `planning/04-assignment-brief-and-audit.png` | The pasted brief and the audit with two improvement options | Prompt 18, [audit](../docs/assignment-audit.md) | To capture |

## AI interactions

| File | Shows | Related | Status |
| ---- | ----- | ------- | ------ |
| `ai-interactions/01-phase-01-foundation.png` | `Start Phase 1` and the phase report | Prompt 2 | To capture |
| `ai-interactions/02-phase-02-authentication.png` | `start Phase 2` and the phase report | Prompt 3 | To capture |
| `ai-interactions/03-phase-03-farms.png` | `Start Phase 3` and the phase report | Prompt 4 | To capture |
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
| `ai-interactions/20-other-ai-audit-claude-removal-declined.png` | The other tool's audit of the old copy, pasted, and the agent declining to remove Claude from the documentation | Prompt 21, [interaction log](../docs/ai/ai-interaction-log.md) | To capture |
| `ai-interactions/21-second-model-code-review.png` | Antigravity (`Gemini 4 Hydrogen`) running the code review and audit of `C:\Users\laksh\agriculture` | Prompt 22, [code review prompt](../docs/ai/second-model-code-review-prompt.md), [review response](../docs/ai/second-model-code-review-response.md) | To capture from Antigravity chat |
| `ai-interactions/22a-review-follow-up-docker-approval.png` | The review follow-up prompt, and the agent asking before repairing Docker | Prompt 23, [the prompt](../docs/ai/prompts/2026-12-03-review-follow-up.md) | To capture |
| `ai-interactions/22b-review-follow-up-results.png` | The agent's final report: commands, results, decisions on the review's follow-ups | Prompt 23, [implementation log](../docs/implementation-log.md), [testing](../docs/testing.md) | To capture |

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

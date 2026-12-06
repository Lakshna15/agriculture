# Closing the remaining gaps (prompt 32)

Sent at 2026-12-06 01:04:26 UTC to Claude Code. The author asked for seven steps, each ending
in a short report; what came back is in the [prompt log](../prompt-log.md). Reproduced exactly
as sent, inside a code block so that Markdown does not turn its lines into lists.

---

````text
Context: This is my final project for AI-Assisted Software Engineering. The course brief is
in docs/assignment-audit.md and the evidence index is screenshots/README.md. I want to close
the remaining gaps before submission. Work locally only: do not run git commit, push, or
change commit history. I will commit and push myself.

Do these in order and stop after each numbered step with a short report.

1. Missing screenshot checklist
   Compare docs/ai/prompt-log.md with screenshots/README.md and list every prompt (Claude
   Code 1-31 and Antigravity A1-A7, B1-B13) that has no image file in screenshots/.
   For each one give: prompt number, the exact text I should search for to find it in the
   Claude Code or Antigravity history, and the exact file name and folder to save it as.
   Put the most important ones first: kickoff v1 and v2 (16, 17), the brief and audit (18),
   Go with Option A (19), the pasted audit and Claude-removal decline (21), the review
   follow-up (23), and Antigravity A3, A4, B1 and B11.
   Then wait. I will capture them and tell you when they are in the folder.

2. Fix the evidence index
   Once I say the captures are in, check each file exists, then update the Status column
   in screenshots/README.md and the Screenshot column in docs/ai/prompt-log.md so they
   match what is actually on disk. Remove contradictions (for example, prompt 31 says the
   Antigravity images were recreated but the folder is missing). Anything still not
   captured must say "Not captured". Never mark something captured that is not on disk.
   Remove the line "New prompts are added here as they are sent." from the prompt log.

3. Commit date disclosure
   Add a short "Commit history note" to the README, under section 3 or 6. State plainly
   that commits 95de2c3, 28371a8, efffecb and 3313942 (and f677d83) were created on
   2026-12-03 and 2026-12-04 by Antigravity at my request, with author dates set earlier
   to match when the work was done, and link to prompt-log.md B1 and B6. Neutral and
   factual, 3-4 sentences, no excuses.

4. Model selection
   Do not write my reasons for me. Ask me 3 short questions about why I used Claude Opus
   5.5 for building, why Gemini 4 Hydrogen in Antigravity for review, and what I would
   give to a smaller or faster model next time. Then turn my answers into a short
   "Why these models" paragraph in README section 3, keeping my wording.

5. Engineering reflection (README section 5)
   I am rewriting section 5 myself. Do not draft it. When I paste my version, only
   (a) check every factual claim against the logs and code and list anything wrong, and
   (b) point out sentences that are vague. Do not rewrite my sentences. Then replace the
   current section 5 and its Gemini authorship note with my text and a new note saying
   I wrote it and Claude Code fact-checked it.

6. Development screenshots
   Tell me the exact commands to rerun the fault-injection checks (lock removed, the
   COMPLETED-offer test failing) so I can screenshot the failing and then passing runs
   for screenshots/development/ (01-03 in the index). Revert any code change you make
   for this, and run the full backend test suite afterwards to confirm everything passes.

7. Final check
   Re-check all links in the README, docs/ and screenshots/README.md, rerun the backend
   and frontend tests, and update docs/assignment-audit.md so every brief requirement
   shows its real status. Report what is still open.
````

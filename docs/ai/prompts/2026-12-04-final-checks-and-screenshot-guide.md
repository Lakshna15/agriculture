# Final checks and screenshot guide prompt (prompt 24)

Sent at 2026-12-04 00:40:16 UTC to Claude Code. Antigravity drafted it at the author's request
(B10 in the [prompt log](../prompt-log.md)), after Antigravity had written README section 5
(B7 to B9). Reproduced exactly as sent.

---

Work strictly inside C:\Users\laksh\agriculture (never C:\Projects\farm2local) and follow every rule in CLAUDE.md. Do NOT modify application source code or tests, do NOT overwrite Section 5 ("Engineering Reflection") in README.md, do NOT run Git commands, and do NOT fabricate or generate fake screenshots.

I need everything remaining so I can finish my manual screenshot capture and submit the GitHub link. Please do the following:

1. Archive Prompt 21 in full
   - Extract the exact text of Prompt 21 (the Dec 3 pasted message) from the Claude Code session transcript in C:\Users\laksh\.claude\projects\C--Users-laksh-agriculture\ and save it under docs/ai/prompts/ (matching the naming style of the existing prompt files).
   - Link that saved file from docs/ai/prompt-log.md and screenshots/README.md.

2. Check personal path exposure
   - List the exact files and lines where my Windows path (C:\Users\laksh\agriculture) appears in tracked files so I can decide whether to keep or anonymize them before the final commit. Do not edit them unless needed; just show me the exact lines.

3. Verify all documentation and links after the README Section 5 edit
   - Re-run the markdown link checker across README.md, CLAUDE.md, docs/, and screenshots/README.md to confirm zero broken links and all 6 required README sections are present and complete.
   - Check every item in the course brief (Sections 1A, 1B, 1C, 2, 3A, 3B, 3C) against the current repository state and confirm nothing is missing except the conversation screenshots and final Git commit/push.

4. Give me an exact Screenshot Capture Guide from the real transcripts
   - Using the actual timestamps and messages in C:\Users\laksh\.claude\projects\C--Users-laksh-agriculture\, give me an ordered checklist for every screenshot marked "To capture" in screenshots/README.md (planning/, ai-interactions/, and development/).
   - For each item, print:
     a) The exact target path and filename where I should save the PNG (e.g., C:\Users\laksh\agriculture\screenshots\planning\01-master-specification-prompt.png)
     b) The exact local date/time (Eastern time) and session so I know which Claude Code chat to open
     c) A short, unique phrase from the prompt or response I can use to find it quickly in the conversation
     d) Exactly what needs to be visible in the screenshot frame (and note that 21-second-model-code-review.png comes from Antigravity, not Claude Code).

5. Update docs/ai/prompt-log.md with this prompt and its UTC timestamp, and confirm no tests or application files were touched.

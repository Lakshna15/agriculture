# Section 5, revised by the author (prompt 40)

Sent at 2026-12-06 03:19:07 UTC to Claude Code, after the fact-check of the first version
([prompt 39](2026-12-06-section-5-author-answers.md)). This is the text in README section 5.
Reproduced exactly as sent.

---

1. Without AI, how would you have built this?
I would have started with one Grow-On-Demand workflow. I’d have designed the PostgreSQL tables, written the FastAPI endpoints, and connected them to a simple React screen. Once I could test that workflow from start to finish, I’d have moved on to notifications and analytics.

2. What did AI help you do better or faster?
The specification already laid out ten phases. I prompted Claude Code one phase at a time, and it wrote the code over ten days, from October 6 through October 15. A second model also reviewed the customer notification for when a farmer offers to grow a requested crop. It identified a gap in the tests for offers marked COMPLETED. Adding that regression test meant future changes would be checked against the completed-offer case too.

3. What did AI make harder or worse?
Using two agents made it harder for me to tell which changes were in my working copy. Antigravity audited and edited a different copy of Farm2Local. When I pasted its findings into Claude Code, Claude Code confirmed that none of Antigravity’s edits were in my copy. Every feature Antigravity had reported as missing was already there. I spent time checking findings that didn’t apply to the version I was building.

4. What did you learn about building software with AI?
I learned to include a visual check when deciding whether a feature is finished. All 627 backend tests, the notifications page tests, and all four browser tests had passed. When Claude Code reviewed the screenshots, it spotted the outdated subtitle “News about the crops you committed to” and fixed it. On my next project, I’ll read each changed screen from the user’s point of view before I sign off.
